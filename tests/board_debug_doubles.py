"""The board debugging part of the scripted inspector (looper-srv#17): a board at a probe."""

from __future__ import annotations

from collections.abc import Sequence

from looper.application.ports import SimulationRefusedError
from looper.domain.model.registers import (
    FieldValue,
    Peripheral,
    PeripheralRegister,
    RegisterField,
    RegisterMap,
    RegisterValue,
)
from looper.domain.model.rtt import RttBlock, RttBytes, RttChannelInfo
from looper.domain.model.target import Target

#: A Nucleo-L152RE that runs.
RUNNING = Target(
    chip="STM32L152RETx",
    core_state="running",
    probe_text="ST-Link V2-1 (0483:3752, 066BFF54)",
)

#: GPIOA's input register, and USART2's status register, whose reading clears RXNE.
REGISTER_MAP = RegisterMap(
    source_text="looper_test.svd · 2 peripherals · 2 registers",
    peripherals=(
        Peripheral(
            "GPIOA",
            "GPIO",
            0x4002_0000,
            registers=(
                PeripheralRegister(1, "IDR", 0x4002_0010, fields=(RegisterField("IDR5", 5, 1),)),
            ),
        ),
        Peripheral(
            "USART2",
            "USART",
            0x4000_4400,
            registers=(
                PeripheralRegister(
                    2,
                    "SR",
                    0x4000_4400,
                    read_has_side_effect=True,
                    side_effect_text="Reading clears RXNE; it is read only when you ask.",
                ),
            ),
        ),
    ),
)

#: What the scripted chip holds: PA5 high, and RXNE set.
CHIP = {
    1: RegisterValue(1, 0x20, "0x0000_0020", (FieldValue("IDR5", 1, "1"),), read=True),
    2: RegisterValue(2, 0x20, "0x0000_0020", (FieldValue("RXNE", 1, "1"),), read=True),
}

#: The debug firmware's control block: an up and a down channel named Terminal.
RTT_BLOCK = RttBlock(
    text="RTT control block at 0x20000018 (_SEGGER_RTT): 1 up, 1 down channels",
    found=True,
    channels=(
        RttChannelInfo(0, "up", "Terminal", 256, "skips when full"),
        RttChannelInfo(0, "down", "Terminal", 16, "skips when full"),
    ),
)

#: What a server that runs a simulation says when asked about a board.
NO_BOARD = "ObserveTarget answers on a board at a probe; this server runs a simulation."


class ScriptedBoardDebug:
    """Answers as a board at a probe would, or refuses as a simulation does."""

    def __init__(self) -> None:
        self.target = RUNNING
        self.board_debug_refusal = ""
        self.register_map = REGISTER_MAP
        self.register_reads: list[tuple[tuple[int, ...], bool]] = []
        self.rtt_block = RTT_BLOCK
        self.rtt_bytes: list[RttBytes] = []
        self.rtt_written: list[tuple[int, bytes]] = []

    def read_target(self) -> Target:
        self._refuse_without_a_board()
        return self.target

    def describe_registers(self) -> RegisterMap:
        self._refuse_without_a_board()
        return self.register_map

    def read_registers(
        self,
        register_ids: Sequence[int],
        with_side_effects: bool,  # noqa: FBT001 - the port's flag
    ) -> tuple[RegisterValue, ...]:
        """The chip's values; one whose reading changes the chip is left unread unless asked."""
        self._refuse_without_a_board()
        self.register_reads.append((tuple(register_ids), with_side_effects))
        changes_the_chip = {
            register.register_id
            for peripheral in self.register_map.peripherals
            for register in peripheral.registers
            if register.read_has_side_effect
        }
        return tuple(
            CHIP[one] if with_side_effects or one not in changes_the_chip else RegisterValue(one)
            for one in register_ids
        )

    def read_rtt(self) -> RttBlock:
        self._refuse_without_a_board()
        return self.rtt_block

    def write_rtt(self, channel: int, data: bytes) -> None:
        """Write into a down channel; the firmware echoes it up, as the debug firmware does."""
        self._refuse_without_a_board()
        downs = {one.channel for one in self.rtt_block.channels if one.direction == "down"}
        if channel not in downs:
            raise SimulationRefusedError(f"RTT channel {channel} is not a down channel.")
        self.rtt_written.append((channel, data))
        self.firmware_says(data, channel=channel)

    def firmware_says(self, data: bytes, channel: int = 0) -> None:
        """Put the firmware's output into the stream, after every event there."""
        next_seq = max((one.event_seq for one in self.rtt_bytes), default=-1) + 1
        self.rtt_bytes.append(RttBytes(next_seq, channel, "up", data))

    def _refuse_without_a_board(self) -> None:
        if self.board_debug_refusal:
            raise SimulationRefusedError(self.board_debug_refusal)
