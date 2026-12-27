from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ContractVersion(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTRACT_VERSION_UNSPECIFIED: _ClassVar[ContractVersion]
    CONTRACT_VERSION_CURRENT: _ClassVar[ContractVersion]

class Refusal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REFUSAL_NONE: _ClassVar[Refusal]
    REFUSAL_LATE: _ClassVar[Refusal]
    REFUSAL_UNKNOWN_TARGET: _ClassVar[Refusal]
    REFUSAL_NOT_ACCEPTED: _ClassVar[Refusal]
    REFUSAL_QUEUE_FULL: _ClassVar[Refusal]
    REFUSAL_WRONG_EPOCH: _ClassVar[Refusal]
    REFUSAL_INVALID: _ClassVar[Refusal]
    REFUSAL_WRONG_MODE: _ClassVar[Refusal]
    REFUSAL_OTHER: _ClassVar[Refusal]
    REFUSAL_RESETTING: _ClassVar[Refusal]

class TimeParameterKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIME_PARAMETER_KIND_INTEGER: _ClassVar[TimeParameterKind]
    TIME_PARAMETER_KIND_REAL: _ClassVar[TimeParameterKind]

class TimeModelOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIME_MODEL_ORIGIN_DEFAULT: _ClassVar[TimeModelOrigin]
    TIME_MODEL_ORIGIN_DEFINITION: _ClassVar[TimeModelOrigin]
    TIME_MODEL_ORIGIN_COMMAND_LINE: _ClassVar[TimeModelOrigin]
    TIME_MODEL_ORIGIN_RESTART: _ClassVar[TimeModelOrigin]

class StartedBy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STARTED_BY_UNSPECIFIED: _ClassVar[StartedBy]
    STARTED_BY_TERMINAL: _ClassVar[StartedBy]
    STARTED_BY_WINDOW: _ClassVar[StartedBy]
    STARTED_BY_TEST: _ClassVar[StartedBy]

class ClientKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLIENT_KIND_UNSPECIFIED: _ClassVar[ClientKind]
    CLIENT_KIND_WINDOW: _ClassVar[ClientKind]
    CLIENT_KIND_TEST: _ClassVar[ClientKind]
    CLIENT_KIND_SCRIPT: _ClassVar[ClientKind]

class Edition(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EDITION_FREE: _ClassVar[Edition]
    EDITION_PRO: _ClassVar[Edition]

class ProFeature(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PRO_FEATURE_UNSPECIFIED: _ClassVar[ProFeature]
    PRO_FEATURE_ARCHITECTURE: _ClassVar[ProFeature]
    PRO_FEATURE_BOOTLOADER: _ClassVar[ProFeature]
    PRO_FEATURE_RUN_FINDINGS: _ClassVar[ProFeature]
    PRO_FEATURE_SCENARIOS: _ClassVar[ProFeature]
    PRO_FEATURE_HARDWARE: _ClassVar[ProFeature]
    PRO_FEATURE_BENCH: _ClassVar[ProFeature]
    PRO_FEATURE_BREAKOUT_REAL_PORT: _ClassVar[ProFeature]
    PRO_FEATURE_SCHEMATIC: _ClassVar[ProFeature]
    PRO_FEATURE_CIRCUITS: _ClassVar[ProFeature]
    PRO_FEATURE_FUZZING: _ClassVar[ProFeature]

class Capability(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CAPABILITY_UNSPECIFIED: _ClassVar[Capability]
    CAPABILITY_PACED: _ClassVar[Capability]
    CAPABILITY_JOBS: _ClassVar[Capability]
    CAPABILITY_BUS_TIME: _ClassVar[Capability]
    CAPABILITY_REPLY_RULES: _ClassVar[Capability]
    CAPABILITY_DEVICE_ACTIONS: _ClassVar[Capability]
    CAPABILITY_SOURCES: _ClassVar[Capability]
    CAPABILITY_LINE_COUNTS: _ClassVar[Capability]
    CAPABILITY_DEBUGGER: _ClassVar[Capability]
    CAPABILITY_LEVELS: _ClassVar[Capability]
    CAPABILITY_READ_BY_TIME: _ClassVar[Capability]
    CAPABILITY_TRIGGERS: _ClassVar[Capability]
    CAPABILITY_ARCHITECTURE: _ClassVar[Capability]
    CAPABILITY_RESET: _ClassVar[Capability]
    CAPABILITY_FLASH: _ClassVar[Capability]
    CAPABILITY_BOOT: _ClassVar[Capability]
    CAPABILITY_INTERRUPTS: _ClassVar[Capability]
    CAPABILITY_DMA: _ClassVar[Capability]
    CAPABILITY_DMA_GUARD: _ClassVar[Capability]
    CAPABILITY_CHAINS: _ClassVar[Capability]
    CAPABILITY_HARDWARE: _ClassVar[Capability]
    CAPABILITY_BUS_WIRES: _ClassVar[Capability]
    CAPABILITY_LANE_SUMMARY: _ClassVar[Capability]
    CAPABILITY_PWM: _ClassVar[Capability]
    CAPABILITY_PIN_MEASURE: _ClassVar[Capability]
    CAPABILITY_GRAPH_EDGES: _ClassVar[Capability]
    CAPABILITY_MOVING_GENERATORS: _ClassVar[Capability]
    CAPABILITY_SIGNAL_LOGIC: _ClassVar[Capability]
    CAPABILITY_PIN_DELAY: _ClassVar[Capability]
    CAPABILITY_GRAPH_GROUPS: _ClassVar[Capability]
    CAPABILITY_BOARD: _ClassVar[Capability]
    CAPABILITY_SIGNAL_LIMITS: _ClassVar[Capability]
    CAPABILITY_BENCH: _ClassVar[Capability]
    CAPABILITY_BREAKOUTS: _ClassVar[Capability]
    CAPABILITY_WATCH_FORMAT: _ClassVar[Capability]
    CAPABILITY_FOOTPRINT: _ClassVar[Capability]
    CAPABILITY_DEBUG_HALT: _ClassVar[Capability]
    CAPABILITY_CALL_SITES: _ClassVar[Capability]
    CAPABILITY_CONTENT_TRIGGERS: _ClassVar[Capability]
    CAPABILITY_COUNTING_RESTART: _ClassVar[Capability]
    CAPABILITY_CYCLES: _ClassVar[Capability]
    CAPABILITY_BOARD_WRITES: _ClassVar[Capability]
    CAPABILITY_BOARD_DEBUGGER: _ClassVar[Capability]
    CAPABILITY_FAULT_ANALYSIS: _ClassVar[Capability]
    CAPABILITY_PERIPHERAL_REGISTERS: _ClassVar[Capability]
    CAPABILITY_RTT: _ClassVar[Capability]
    CAPABILITY_BOARD_PARTS: _ClassVar[Capability]
    CAPABILITY_BOARD_WIRING: _ClassVar[Capability]
    CAPABILITY_SCHEMATIC: _ClassVar[Capability]
    CAPABILITY_BENCH_UART: _ClassVar[Capability]
    CAPABILITY_BENCH_PINS: _ClassVar[Capability]
    CAPABILITY_BENCH_PAGE: _ClassVar[Capability]
    CAPABILITY_BENCH_LOOSE: _ClassVar[Capability]
    CAPABILITY_BENCH_BREAKOUTS: _ClassVar[Capability]
    CAPABILITY_SIGNAL_FEEDBACK: _ClassVar[Capability]
    CAPABILITY_OPEN_DRAIN: _ClassVar[Capability]
    CAPABILITY_CIRCUITS: _ClassVar[Capability]
    CAPABILITY_SWITCH_NETWORKS: _ClassVar[Capability]
    CAPABILITY_SCENARIOS: _ClassVar[Capability]
    CAPABILITY_DEVICE_REGISTERS: _ClassVar[Capability]
    CAPABILITY_PWM_LEGS: _ClassVar[Capability]
    CAPABILITY_PACKAGES: _ClassVar[Capability]
    CAPABILITY_BUS_DECODE: _ClassVar[Capability]
    CAPABILITY_BUS_ETHERNET: _ClassVar[Capability]
    CAPABILITY_PWM_LEG_TRIGGERS: _ClassVar[Capability]
    CAPABILITY_SCHEMATIC_VIEW: _ClassVar[Capability]
    CAPABILITY_SCHEMATIC_LIVE: _ClassVar[Capability]
    CAPABILITY_FUZZING: _ClassVar[Capability]
    CAPABILITY_INPUT_FAULTS: _ClassVar[Capability]
    CAPABILITY_CRASH_VIEW: _ClassVar[Capability]

class ServerMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SERVER_MODE_SIMULATION: _ClassVar[ServerMode]
    SERVER_MODE_STATIC: _ClassVar[ServerMode]
    SERVER_MODE_HARDWARE: _ClassVar[ServerMode]

class ClockMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLOCK_MODE_HELD: _ClassVar[ClockMode]
    CLOCK_MODE_PACED: _ClassVar[ClockMode]
    CLOCK_MODE_MAX: _ClassVar[ClockMode]

class EventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_KIND_UNSPECIFIED: _ClassVar[EventKind]
    EVENT_KIND_SAMPLE: _ClassVar[EventKind]
    EVENT_KIND_PIN: _ClassVar[EventKind]
    EVENT_KIND_EXCHANGE: _ClassVar[EventKind]
    EVENT_KIND_CALL: _ClassVar[EventKind]
    EVENT_KIND_COMMAND: _ClassVar[EventKind]
    EVENT_KIND_JOB: _ClassVar[EventKind]
    EVENT_KIND_FAULT: _ClassVar[EventKind]
    EVENT_KIND_RUN: _ClassVar[EventKind]
    EVENT_KIND_TRIGGER: _ClassVar[EventKind]
    EVENT_KIND_RESET: _ClassVar[EventKind]
    EVENT_KIND_FLASH: _ClassVar[EventKind]
    EVENT_KIND_INTERRUPT: _ClassVar[EventKind]
    EVENT_KIND_DMA: _ClassVar[EventKind]
    EVENT_KIND_CHAIN: _ClassVar[EventKind]
    EVENT_KIND_TASK: _ClassVar[EventKind]
    EVENT_KIND_PWM: _ClassVar[EventKind]
    EVENT_KIND_GRAPH_SWITCH: _ClassVar[EventKind]
    EVENT_KIND_BREAKOUT: _ClassVar[EventKind]
    EVENT_KIND_RTT: _ClassVar[EventKind]
    EVENT_KIND_SWITCHING: _ClassVar[EventKind]

class InterruptEventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INTERRUPT_EVENT_PENDING: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_ENTERED: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_LEFT: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_LOST: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_LOCKED: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_STORM: _ClassVar[InterruptEventKind]
    INTERRUPT_EVENT_RAN: _ClassVar[InterruptEventKind]

class DmaEventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DMA_EVENT_START: _ClassVar[DmaEventKind]
    DMA_EVENT_HALF: _ClassVar[DmaEventKind]
    DMA_EVENT_COMPLETE: _ClassVar[DmaEventKind]
    DMA_EVENT_IDLE: _ClassVar[DmaEventKind]
    DMA_EVENT_STOPPED: _ClassVar[DmaEventKind]
    DMA_EVENT_OVERRUN: _ClassVar[DmaEventKind]
    DMA_EVENT_ACCESS: _ClassVar[DmaEventKind]
    DMA_EVENT_UNCLAIMED: _ClassVar[DmaEventKind]
    DMA_EVENT_GUARD_OFF: _ClassVar[DmaEventKind]
    DMA_EVENT_GUARD_SHARED: _ClassVar[DmaEventKind]

class DmaAccess(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DMA_ACCESS_UNSPECIFIED: _ClassVar[DmaAccess]
    DMA_ACCESS_UNWRITTEN: _ClassVar[DmaAccess]
    DMA_ACCESS_UNANNOUNCED: _ClassVar[DmaAccess]
    DMA_ACCESS_CONFLICT: _ClassVar[DmaAccess]
    DMA_ACCESS_OVERWRITE: _ClassVar[DmaAccess]

class DmaGuardOff(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DMA_GUARD_OFF_UNSPECIFIED: _ClassVar[DmaGuardOff]
    DMA_GUARD_OFF_BUDGET: _ClassVar[DmaGuardOff]
    DMA_GUARD_OFF_DEBUGGER: _ClassVar[DmaGuardOff]
    DMA_GUARD_OFF_STACK: _ClassVar[DmaGuardOff]
    DMA_GUARD_OFF_UNAVAILABLE: _ClassVar[DmaGuardOff]

class FlashMarkKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FLASH_MARK_UNSPECIFIED: _ClassVar[FlashMarkKind]
    FLASH_MARK_WRITE: _ClassVar[FlashMarkKind]
    FLASH_MARK_ERASE: _ClassVar[FlashMarkKind]
    FLASH_MARK_VIOLATION: _ClassVar[FlashMarkKind]
    FLASH_MARK_CUT: _ClassVar[FlashMarkKind]

class ChangeSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANGE_SOURCE_UNSPECIFIED: _ClassVar[ChangeSource]
    CHANGE_SOURCE_FIRMWARE: _ClassVar[ChangeSource]
    CHANGE_SOURCE_CLIENT: _ClassVar[ChangeSource]

class ResetCause(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESET_CAUSE_UNSPECIFIED: _ClassVar[ResetCause]
    RESET_CAUSE_POWER_ON: _ClassVar[ResetCause]
    RESET_CAUSE_SOFTWARE: _ClassVar[ResetCause]
    RESET_CAUSE_WATCHDOG: _ClassVar[ResetCause]
    RESET_CAUSE_PIN: _ClassVar[ResetCause]
    RESET_CAUSE_BROWN_OUT: _ClassVar[ResetCause]

class LifeEndReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LIFE_END_REASON_UNSPECIFIED: _ClassVar[LifeEndReason]
    LIFE_END_REASON_RESET: _ClassVar[LifeEndReason]
    LIFE_END_REASON_JUMP: _ClassVar[LifeEndReason]
    LIFE_END_REASON_POWER_CUT: _ClassVar[LifeEndReason]
    LIFE_END_REASON_FAULT: _ClassVar[LifeEndReason]

class EnteredBy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ENTERED_BY_UNSPECIFIED: _ClassVar[EnteredBy]
    ENTERED_BY_RESET: _ClassVar[EnteredBy]
    ENTERED_BY_JUMP: _ClassVar[EnteredBy]
    ENTERED_BY_POWER_ON: _ClassVar[EnteredBy]

class LossReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LOSS_REASON_UNSPECIFIED: _ClassVar[LossReason]
    LOSS_REASON_RING_FULL: _ClassVar[LossReason]
    LOSS_REASON_CLIENT_TOO_SLOW: _ClassVar[LossReason]
    LOSS_REASON_RETENTION: _ClassVar[LossReason]

class EthernetLoss(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ETHERNET_LOSS_NONE: _ClassVar[EthernetLoss]
    ETHERNET_LOSS_LINK_DOWN: _ClassVar[EthernetLoss]
    ETHERNET_LOSS_BUFFER_TOO_SHORT: _ClassVar[EthernetLoss]
    ETHERNET_LOSS_QUEUE_FULL: _ClassVar[EthernetLoss]

class Direction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DIRECTION_UNSPECIFIED: _ClassVar[Direction]
    DIRECTION_OUTBOUND: _ClassVar[Direction]
    DIRECTION_INBOUND: _ClassVar[Direction]

class Source(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOURCE_FIRMWARE: _ClassVar[Source]
    SOURCE_CLIENT: _ClassVar[Source]
    SOURCE_JOB: _ClassVar[Source]
    SOURCE_RULE: _ClassVar[Source]
    SOURCE_COMPONENT: _ClassVar[Source]
    SOURCE_CHAIN: _ClassVar[Source]
    SOURCE_GRAPH: _ClassVar[Source]
    SOURCE_LINK: _ClassVar[Source]
    SOURCE_HOST: _ClassVar[Source]

class TriggerMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRIGGER_MODE_SINGLE: _ClassVar[TriggerMode]
    TRIGGER_MODE_NORMAL: _ClassVar[TriggerMode]

class EdgePolarity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EDGE_RISE: _ClassVar[EdgePolarity]
    EDGE_FALL: _ClassVar[EdgePolarity]
    EDGE_ANY: _ClassVar[EdgePolarity]

class Comparison(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CMP_EQ: _ClassVar[Comparison]
    CMP_NE: _ClassVar[Comparison]
    CMP_LT: _ClassVar[Comparison]
    CMP_LE: _ClassVar[Comparison]
    CMP_GT: _ClassVar[Comparison]
    CMP_GE: _ClassVar[Comparison]

class PwmTest(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PWM_TEST_DUTY: _ClassVar[PwmTest]
    PWM_TEST_ENABLED: _ClassVar[PwmTest]
    PWM_TEST_DISABLED: _ClassVar[PwmTest]

class ExchangeUnit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXCHANGE_UNIT_UNSPECIFIED: _ClassVar[ExchangeUnit]
    EXCHANGE_UNIT_BYTE: _ClassVar[ExchangeUnit]
    EXCHANGE_UNIT_WRITE: _ClassVar[ExchangeUnit]
    EXCHANGE_UNIT_LINE: _ClassVar[ExchangeUnit]
    EXCHANGE_UNIT_FRAME: _ClassVar[ExchangeUnit]
    EXCHANGE_UNIT_TRANSACTION: _ClassVar[ExchangeUnit]

class FaultKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FAULT_KIND_NONE: _ClassVar[FaultKind]
    FAULT_KIND_HARD: _ClassVar[FaultKind]
    FAULT_KIND_MEM_MANAGE: _ClassVar[FaultKind]
    FAULT_KIND_BUS: _ClassVar[FaultKind]
    FAULT_KIND_USAGE: _ClassVar[FaultKind]
    FAULT_KIND_SECURE: _ClassVar[FaultKind]
    FAULT_KIND_LOCKUP: _ClassVar[FaultKind]

class RttDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RTT_UP: _ClassVar[RttDirection]
    RTT_DOWN: _ClassVar[RttDirection]

class CoreState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CORE_STATE_UNSPECIFIED: _ClassVar[CoreState]
    CORE_STATE_RUNNING: _ClassVar[CoreState]
    CORE_STATE_HALTED: _ClassVar[CoreState]
    CORE_STATE_RESET: _ClassVar[CoreState]
    CORE_STATE_LOCKED_UP: _ClassVar[CoreState]
    CORE_STATE_DETACHED: _ClassVar[CoreState]

class HeaderState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEADER_STATE_UNSPECIFIED: _ClassVar[HeaderState]
    HEADER_STATE_EMPTY: _ClassVar[HeaderState]
    HEADER_STATE_VALID: _ClassVar[HeaderState]
    HEADER_STATE_BROKEN: _ClassVar[HeaderState]
    HEADER_STATE_UNKNOWN_IMAGE: _ClassVar[HeaderState]
    HEADER_STATE_NO_HEADER: _ClassVar[HeaderState]

class FlashActivity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FLASH_ACTIVITY_ANY: _ClassVar[FlashActivity]
    FLASH_ACTIVITY_WRITE: _ClassVar[FlashActivity]
    FLASH_ACTIVITY_ERASE: _ClassVar[FlashActivity]

class InputFaultKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INPUT_FAULT_NONE: _ClassVar[InputFaultKind]
    INPUT_FAULT_STUCK: _ClassVar[InputFaultKind]
    INPUT_FAULT_SHORT_TO_GROUND: _ClassVar[InputFaultKind]
    INPUT_FAULT_SHORT_TO_SUPPLY: _ClassVar[InputFaultKind]
    INPUT_FAULT_OPEN: _ClassVar[InputFaultKind]

class BusDecoderDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BUS_DECODER_DIRECTION_UNSPECIFIED: _ClassVar[BusDecoderDirection]
    BUS_DECODER_DIRECTION_SENT: _ClassVar[BusDecoderDirection]
    BUS_DECODER_DIRECTION_RECEIVED: _ClassVar[BusDecoderDirection]
    BUS_DECODER_DIRECTION_BOTH: _ClassVar[BusDecoderDirection]

class BusDecoderState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BUS_DECODER_STATE_UNSPECIFIED: _ClassVar[BusDecoderState]
    BUS_DECODER_STATE_DECODES: _ClassVar[BusDecoderState]
    BUS_DECODER_STATE_FAILED: _ClassVar[BusDecoderState]
    BUS_DECODER_STATE_FILE_CHANGED: _ClassVar[BusDecoderState]

class PinPull(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PIN_PULL_NONE: _ClassVar[PinPull]
    PIN_PULL_UP: _ClassVar[PinPull]
    PIN_PULL_DOWN: _ClassVar[PinPull]

class WatchFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WATCH_FORMAT_NATURAL: _ClassVar[WatchFormat]
    WATCH_FORMAT_DECIMAL: _ClassVar[WatchFormat]
    WATCH_FORMAT_HEX: _ClassVar[WatchFormat]
    WATCH_FORMAT_BINARY: _ClassVar[WatchFormat]
    WATCH_FORMAT_CHAR: _ClassVar[WatchFormat]

class BudgetState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BUDGET_NONE: _ClassVar[BudgetState]
    BUDGET_OK: _ClassVar[BudgetState]
    BUDGET_NEAR: _ClassVar[BudgetState]
    BUDGET_OVER: _ClassVar[BudgetState]
    BUDGET_FULL: _ClassVar[BudgetState]

class SectionKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SECTION_OTHER: _ClassVar[SectionKind]
    SECTION_TEXT: _ClassVar[SectionKind]
    SECTION_RODATA: _ClassVar[SectionKind]
    SECTION_DATA: _ClassVar[SectionKind]
    SECTION_BSS: _ClassVar[SectionKind]
    SECTION_STACK_HEAP: _ClassVar[SectionKind]

class WireFieldKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WIRE_FIELD_UNSPECIFIED: _ClassVar[WireFieldKind]
    WIRE_FIELD_SOF: _ClassVar[WireFieldKind]
    WIRE_FIELD_ID: _ClassVar[WireFieldKind]
    WIRE_FIELD_RTR: _ClassVar[WireFieldKind]
    WIRE_FIELD_IDE: _ClassVar[WireFieldKind]
    WIRE_FIELD_DLC: _ClassVar[WireFieldKind]
    WIRE_FIELD_DATA: _ClassVar[WireFieldKind]
    WIRE_FIELD_CRC: _ClassVar[WireFieldKind]
    WIRE_FIELD_ACK: _ClassVar[WireFieldKind]
    WIRE_FIELD_EOF: _ClassVar[WireFieldKind]
    WIRE_FIELD_SRR: _ClassVar[WireFieldKind]
    WIRE_FIELD_RESERVED: _ClassVar[WireFieldKind]
    WIRE_FIELD_DELIMITER: _ClassVar[WireFieldKind]
    WIRE_FIELD_INTERMISSION: _ClassVar[WireFieldKind]
    WIRE_FIELD_STUFF: _ClassVar[WireFieldKind]
    WIRE_FIELD_ERROR_FLAG: _ClassVar[WireFieldKind]
    WIRE_FIELD_START: _ClassVar[WireFieldKind]
    WIRE_FIELD_STOP: _ClassVar[WireFieldKind]

class SourceState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOURCE_STATE_AS_BUILT: _ClassVar[SourceState]
    SOURCE_STATE_CHANGED: _ClassVar[SourceState]
    SOURCE_STATE_MISSING: _ClassVar[SourceState]
    SOURCE_STATE_UNKEPT: _ClassVar[SourceState]
    SOURCE_STATE_ON_DISK: _ClassVar[SourceState]

class SymbolKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYMBOL_KIND_UNSPECIFIED: _ClassVar[SymbolKind]
    SYMBOL_KIND_FUNCTION: _ClassVar[SymbolKind]
    SYMBOL_KIND_ADAPTER_CALL: _ClassVar[SymbolKind]
    SYMBOL_KIND_GLOBAL_VARIABLE: _ClassVar[SymbolKind]
    SYMBOL_KIND_STATIC_VARIABLE: _ClassVar[SymbolKind]
    SYMBOL_KIND_LOCAL_VARIABLE: _ClassVar[SymbolKind]
    SYMBOL_KIND_PARAMETER: _ClassVar[SymbolKind]
    SYMBOL_KIND_FIELD: _ClassVar[SymbolKind]
    SYMBOL_KIND_MACRO: _ClassVar[SymbolKind]
    SYMBOL_KIND_ENUM_CONSTANT: _ClassVar[SymbolKind]
    SYMBOL_KIND_TYPE: _ClassVar[SymbolKind]

class WatchpointAccess(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WATCHPOINT_WRITE: _ClassVar[WatchpointAccess]
    WATCHPOINT_READ: _ClassVar[WatchpointAccess]
    WATCHPOINT_ACCESS: _ClassVar[WatchpointAccess]

class HaltKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HALT_NONE: _ClassVar[HaltKind]
    HALT_REQUEST: _ClassVar[HaltKind]
    HALT_BREAKPOINT: _ClassVar[HaltKind]
    HALT_WATCHPOINT: _ClassVar[HaltKind]
    HALT_STEP: _ClassVar[HaltKind]
    HALT_LOOP_STEP: _ClassVar[HaltKind]
    HALT_RUN_TO: _ClassVar[HaltKind]
    HALT_TRIGGER: _ClassVar[HaltKind]
    HALT_TIME_LIMIT: _ClassVar[HaltKind]
    HALT_IMAGE_BREAK: _ClassVar[HaltKind]
    HALT_FAULT: _ClassVar[HaltKind]
    HALT_HANG: _ClassVar[HaltKind]
    HALT_BENCH: _ClassVar[HaltKind]
    HALT_CRASH: _ClassVar[HaltKind]

class PackagesState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PACKAGES_STATE_NONE: _ClassVar[PackagesState]
    PACKAGES_STATE_FITS: _ClassVar[PackagesState]
    PACKAGES_STATE_LOCK_MISSING: _ClassVar[PackagesState]
    PACKAGES_STATE_LOCK_STALE: _ClassVar[PackagesState]
    PACKAGES_STATE_LOCK_UNREADABLE: _ClassVar[PackagesState]
    PACKAGES_STATE_NOT_FETCHED: _ClassVar[PackagesState]
    PACKAGES_STATE_CHANGED: _ClassVar[PackagesState]
    PACKAGES_STATE_UNUSABLE: _ClassVar[PackagesState]

class RestartPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESTART_PHASE_RUNNING: _ClassVar[RestartPhase]
    RESTART_PHASE_BUILDING: _ClassVar[RestartPhase]
    RESTART_PHASE_RESTARTING: _ClassVar[RestartPhase]

class Tier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TIER_GOOD: _ClassVar[Tier]
    TIER_NOTICEABLE: _ClassVar[Tier]
    TIER_CRITICAL: _ClassVar[Tier]

class EdgeWeights(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EDGE_WEIGHTS_PLACES: _ClassVar[EdgeWeights]
    EDGE_WEIGHTS_RUN_CALLS: _ClassVar[EdgeWeights]

class EdgeRun(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EDGE_RUN_UNKNOWN: _ClassVar[EdgeRun]
    EDGE_RUN_TAKEN: _ClassVar[EdgeRun]
    EDGE_RUN_NOT_TAKEN: _ClassVar[EdgeRun]
    EDGE_RUN_CALLER_NEVER_RAN: _ClassVar[EdgeRun]
    EDGE_RUN_ONLY_AT_RUN: _ClassVar[EdgeRun]

class FindingEvidence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FINDING_EVIDENCE_STATIC: _ClassVar[FindingEvidence]
    FINDING_EVIDENCE_BOTH_RAN: _ClassVar[FindingEvidence]
    FINDING_EVIDENCE_INTERRUPTED: _ClassVar[FindingEvidence]
    FINDING_EVIDENCE_NO_POINT: _ClassVar[FindingEvidence]

class ContextKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTEXT_KIND_MAIN: _ClassVar[ContextKind]
    CONTEXT_KIND_ISR: _ClassVar[ContextKind]
    CONTEXT_KIND_STARTUP: _ClassVar[ContextKind]
    CONTEXT_KIND_TASK: _ClassVar[ContextKind]

class IsrOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ISR_ORIGIN_UNSPECIFIED: _ClassVar[IsrOrigin]
    ISR_ORIGIN_CONTRACT: _ClassVar[IsrOrigin]
    ISR_ORIGIN_VECTOR_TABLE: _ClassVar[IsrOrigin]
    ISR_ORIGIN_ATTRIBUTE: _ClassVar[IsrOrigin]
    ISR_ORIGIN_RULES: _ClassVar[IsrOrigin]

class FrameBytes(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FRAME_BYTES_NONE: _ClassVar[FrameBytes]
    FRAME_BYTES_TARGET: _ClassVar[FrameBytes]
    FRAME_BYTES_HOST_SU: _ClassVar[FrameBytes]
    FRAME_BYTES_HOST_MEASURED: _ClassVar[FrameBytes]

class ModuleUsageState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODULE_USAGE_STATE_NOT_COUNTED: _ClassVar[ModuleUsageState]
    MODULE_USAGE_STATE_NEVER_RAN: _ClassVar[ModuleUsageState]
    MODULE_USAGE_STATE_USED: _ClassVar[ModuleUsageState]
    MODULE_USAGE_STATE_NOTHING_PUBLIC: _ClassVar[ModuleUsageState]

class MemberAccess(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MEMBER_ACCESS_PUBLIC: _ClassVar[MemberAccess]
    MEMBER_ACCESS_PROTECTED: _ClassVar[MemberAccess]
    MEMBER_ACCESS_PRIVATE: _ClassVar[MemberAccess]

class CardTypeKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CARD_TYPE_KIND_STRUCT: _ClassVar[CardTypeKind]
    CARD_TYPE_KIND_UNION: _ClassVar[CardTypeKind]
    CARD_TYPE_KIND_CLASS: _ClassVar[CardTypeKind]
    CARD_TYPE_KIND_INTERFACE: _ClassVar[CardTypeKind]

class NestingKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NESTING_KIND_NONE: _ClassVar[NestingKind]
    NESTING_KIND_INSIDE: _ClassVar[NestingKind]
    NESTING_KIND_ALSO_OUTSIDE: _ClassVar[NestingKind]
    NESTING_KIND_SEVERAL_PARENTS: _ClassVar[NestingKind]

class InnerEntryKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INNER_ENTRY_KIND_RESET: _ClassVar[InnerEntryKind]
    INNER_ENTRY_KIND_RESUME: _ClassVar[InnerEntryKind]
    INNER_ENTRY_KIND_RESET_ON_EXIT: _ClassVar[InnerEntryKind]

class TransitionOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRANSITION_ORIGIN_STATE: _ClassVar[TransitionOrigin]
    TRANSITION_ORIGIN_ANY: _ClassVar[TransitionOrigin]
    TRANSITION_ORIGIN_INIT: _ClassVar[TransitionOrigin]
    TRANSITION_ORIGIN_PARENT_ENTRY: _ClassVar[TransitionOrigin]

class TransitionEvidence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRANSITION_EVIDENCE_CODE: _ClassVar[TransitionEvidence]
    TRANSITION_EVIDENCE_BETWEEN_PASSES: _ClassVar[TransitionEvidence]
    TRANSITION_EVIDENCE_NOT_IN_CODE: _ClassVar[TransitionEvidence]
    TRANSITION_EVIDENCE_OUTSIDE_PARENT: _ClassVar[TransitionEvidence]

class LifelineGrouping(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LIFELINE_GROUPING_MODULES: _ClassVar[LifelineGrouping]
    LIFELINE_GROUPING_CLASSES: _ClassVar[LifelineGrouping]

class LifelineKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LIFELINE_KIND_MODULE: _ClassVar[LifelineKind]
    LIFELINE_KIND_EXTERNAL: _ClassVar[LifelineKind]
    LIFELINE_KIND_DEVICE: _ClassVar[LifelineKind]
    LIFELINE_KIND_ISR: _ClassVar[LifelineKind]
    LIFELINE_KIND_CLASS: _ClassVar[LifelineKind]

class FragmentKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FRAGMENT_KIND_LOOP: _ClassVar[FragmentKind]
    FRAGMENT_KIND_ALT: _ClassVar[FragmentKind]
    FRAGMENT_KIND_OPT: _ClassVar[FragmentKind]
    FRAGMENT_KIND_REF: _ClassVar[FragmentKind]

class MessageKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MESSAGE_KIND_CALL: _ClassVar[MessageKind]
    MESSAGE_KIND_RETURN: _ClassVar[MessageKind]
    MESSAGE_KIND_FOUND: _ClassVar[MessageKind]
    MESSAGE_KIND_HAL: _ClassVar[MessageKind]
    MESSAGE_KIND_BUS: _ClassVar[MessageKind]

class EventRecordingMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_RECORDING_OFF: _ClassVar[EventRecordingMode]
    EVENT_RECORDING_SUMMARY: _ClassVar[EventRecordingMode]
    EVENT_RECORDING_DETAILED: _ClassVar[EventRecordingMode]

class DmaGuard(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DMA_GUARD_OFF: _ClassVar[DmaGuard]
    DMA_GUARD_PRECISE: _ClassVar[DmaGuard]
    DMA_GUARD_COARSE: _ClassVar[DmaGuard]
    DMA_GUARD_DOWNGRADED: _ClassVar[DmaGuard]
    DMA_GUARD_UNAVAILABLE: _ClassVar[DmaGuard]
    DMA_GUARD_DEBUGGER: _ClassVar[DmaGuard]
    DMA_GUARD_STACK: _ClassVar[DmaGuard]
    DMA_GUARD_LOCKED: _ClassVar[DmaGuard]

class RaceStrategy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RACE_STRATEGY_ROUND_ROBIN: _ClassVar[RaceStrategy]

class DbcValueType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DBC_VALUE_TYPE_INTEGER: _ClassVar[DbcValueType]
    DBC_VALUE_TYPE_FLOAT32: _ClassVar[DbcValueType]
    DBC_VALUE_TYPE_FLOAT64: _ClassVar[DbcValueType]

class SwitchReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SWITCH_REASON_UNSPECIFIED: _ClassVar[SwitchReason]
    SWITCH_REASON_YIELD: _ClassVar[SwitchReason]
    SWITCH_REASON_BLOCK: _ClassVar[SwitchReason]
    SWITCH_REASON_TICK: _ClassVar[SwitchReason]
    SWITCH_REASON_ISR: _ClassVar[SwitchReason]
    SWITCH_REASON_RACE: _ClassVar[SwitchReason]
    SWITCH_REASON_START: _ClassVar[SwitchReason]

class TaskState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TASK_STATE_UNSPECIFIED: _ClassVar[TaskState]
    TASK_STATE_RUNNING: _ClassVar[TaskState]
    TASK_STATE_READY: _ClassVar[TaskState]
    TASK_STATE_BLOCKED: _ClassVar[TaskState]
    TASK_STATE_SUSPENDED: _ClassVar[TaskState]
    TASK_STATE_DELETED: _ClassVar[TaskState]

class LaneEvent(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LANE_EVENT_DEFAULT: _ClassVar[LaneEvent]
    LANE_EVENT_RISING: _ClassVar[LaneEvent]
    LANE_EVENT_FALLING: _ClassVar[LaneEvent]
    LANE_EVENT_ANY_EDGE: _ClassVar[LaneEvent]

class PwmAlignment(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PWM_ALIGNMENT_EDGE: _ClassVar[PwmAlignment]
    PWM_ALIGNMENT_CENTER: _ClassVar[PwmAlignment]

class PwmPolarity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PWM_POLARITY_ACTIVE_HIGH: _ClassVar[PwmPolarity]
    PWM_POLARITY_ACTIVE_LOW: _ClassVar[PwmPolarity]

class PwmLegState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PWM_LEG_STATE_UNSPECIFIED: _ClassVar[PwmLegState]
    PWM_LEG_STATE_CHOP: _ClassVar[PwmLegState]
    PWM_LEG_STATE_CHOP_HIGH: _ClassVar[PwmLegState]
    PWM_LEG_STATE_HIGH: _ClassVar[PwmLegState]
    PWM_LEG_STATE_LOW: _ClassVar[PwmLegState]
    PWM_LEG_STATE_OFF: _ClassVar[PwmLegState]

class BoardSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BOARD_SOURCE_RUNTIME: _ClassVar[BoardSource]
    BOARD_SOURCE_FILES: _ClassVar[BoardSource]

class PartOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PART_ORIGIN_NONE: _ClassVar[PartOrigin]
    PART_ORIGIN_GRAPH: _ClassVar[PartOrigin]
    PART_ORIGIN_SCHEMATIC: _ClassVar[PartOrigin]

class JoinKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    JOIN_KIND_CAN: _ClassVar[JoinKind]
    JOIN_KIND_UART: _ClassVar[JoinKind]
    JOIN_KIND_PIN: _ClassVar[JoinKind]

class BenchMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BENCH_MODE_EXACT: _ClassVar[BenchMode]
    BENCH_MODE_LOOSE: _ClassVar[BenchMode]

class BenchPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BENCH_PHASE_ALONE: _ClassVar[BenchPhase]
    BENCH_PHASE_JOINING: _ClassVar[BenchPhase]
    BENCH_PHASE_ON_BENCH: _ClassVar[BenchPhase]
    BENCH_PHASE_LEAVING: _ClassVar[BenchPhase]

class BreakoutKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_KIND_UNSPECIFIED: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_COM: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_TCP: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_PTY: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_SOCKETCAND: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_TRANSPORT: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_SOCKETCAN: _ClassVar[BreakoutKind]
    BREAKOUT_KIND_UDP: _ClassVar[BreakoutKind]

class BreakoutProtocol(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_PROTOCOL_RAW: _ClassVar[BreakoutProtocol]
    BREAKOUT_PROTOCOL_SLCAN: _ClassVar[BreakoutProtocol]

class BreakoutOverflow(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_OVERFLOW_HOLD: _ClassVar[BreakoutOverflow]
    BREAKOUT_OVERFLOW_DROP: _ClassVar[BreakoutOverflow]

class BreakoutOrigin(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_ORIGIN_CLIENT: _ClassVar[BreakoutOrigin]
    BREAKOUT_ORIGIN_LOOPER_TOML: _ClassVar[BreakoutOrigin]
    BREAKOUT_ORIGIN_BOARD_CODE: _ClassVar[BreakoutOrigin]

class CircuitPartClass(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CIRCUIT_PART_GIVEN: _ClassVar[CircuitPartClass]
    CIRCUIT_PART_PARAMETER: _ClassVar[CircuitPartClass]
    CIRCUIT_PART_ASSUMED: _ClassVar[CircuitPartClass]
    CIRCUIT_PART_LEFT_OUT: _ClassVar[CircuitPartClass]
    CIRCUIT_PART_MISSING: _ClassVar[CircuitPartClass]

class CircuitNetRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CIRCUIT_NET_ROLE_INNER: _ClassVar[CircuitNetRole]
    CIRCUIT_NET_ROLE_GROUND: _ClassVar[CircuitNetRole]
    CIRCUIT_NET_ROLE_SUPPLY: _ClassVar[CircuitNetRole]
    CIRCUIT_NET_ROLE_INPUT: _ClassVar[CircuitNetRole]
    CIRCUIT_NET_ROLE_OUTPUT: _ClassVar[CircuitNetRole]

class SwitchingFaultKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SWITCHING_FAULT_NONE: _ClassVar[SwitchingFaultKind]
    SWITCHING_FAULT_STUCK_CLOSED: _ClassVar[SwitchingFaultKind]
    SWITCHING_FAULT_STUCK_OPEN: _ClassVar[SwitchingFaultKind]
    SWITCHING_FAULT_CONTROL_DEAD: _ClassVar[SwitchingFaultKind]
    SWITCHING_FAULT_BOUNCING: _ClassVar[SwitchingFaultKind]

class ContactForm(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTACT_FORM_UNSPECIFIED: _ClassVar[ContactForm]
    CONTACT_FORM_NO: _ClassVar[ContactForm]
    CONTACT_FORM_NC: _ClassVar[ContactForm]
    CONTACT_FORM_CO: _ClassVar[ContactForm]

class ContactState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTACT_STATE_OPEN: _ClassVar[ContactState]
    CONTACT_STATE_CLOSED: _ClassVar[ContactState]
    CONTACT_STATE_MOVING: _ClassVar[ContactState]
    CONTACT_STATE_BOUNCING: _ClassVar[ContactState]

class SwitchingFindingKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SWITCHING_FINDING_UNSPECIFIED: _ClassVar[SwitchingFindingKind]
    SWITCHING_FINDING_RULE: _ClassVar[SwitchingFindingKind]
    SWITCHING_FINDING_TIMING_RULE: _ClassVar[SwitchingFindingKind]
    SWITCHING_FINDING_SHORT: _ClassVar[SwitchingFindingKind]
    SWITCHING_FINDING_BUDGET: _ClassVar[SwitchingFindingKind]
    SWITCHING_FINDING_SCHEMATIC: _ClassVar[SwitchingFindingKind]

class SwitchingCheckKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SWITCHING_CHECK_PATH_CONNECTED: _ClassVar[SwitchingCheckKind]
    SWITCHING_CHECK_PATH_NEVER_CONNECTED: _ClassVar[SwitchingCheckKind]
    SWITCHING_CHECK_NO_RULE_BROKEN: _ClassVar[SwitchingCheckKind]
    SWITCHING_CHECK_BREAK_BEFORE_MAKE: _ClassVar[SwitchingCheckKind]
    SWITCHING_CHECK_WITHIN_BUDGET: _ClassVar[SwitchingCheckKind]

class RunVerdict(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_VERDICT_UNSPECIFIED: _ClassVar[RunVerdict]
    RUN_VERDICT_PASSED: _ClassVar[RunVerdict]
    RUN_VERDICT_FAILED: _ClassVar[RunVerdict]
    RUN_VERDICT_ERROR: _ClassVar[RunVerdict]
    RUN_VERDICT_STOPPED: _ClassVar[RunVerdict]

class ReportFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REPORT_FORMAT_HTML: _ClassVar[ReportFormat]
    REPORT_FORMAT_JSON: _ClassVar[ReportFormat]
    REPORT_FORMAT_JUNIT: _ClassVar[ReportFormat]

class ScenarioTextKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCENARIO_TEXT_FILE: _ClassVar[ScenarioTextKind]
    SCENARIO_TEXT_PYTEST: _ClassVar[ScenarioTextKind]

class SchematicRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCHEMATIC_ROLE_SYMBOL: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_PIN: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_FIELD: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_LABEL: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_SHEET: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_GRAPHIC: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_NO_CONNECT: _ClassVar[SchematicRole]
    SCHEMATIC_ROLE_JUNCTION: _ClassVar[SchematicRole]

class SchematicAnchor(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCHEMATIC_ANCHOR_MIDDLE: _ClassVar[SchematicAnchor]
    SCHEMATIC_ANCHOR_START: _ClassVar[SchematicAnchor]
    SCHEMATIC_ANCHOR_END: _ClassVar[SchematicAnchor]

class SchematicNetKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCHEMATIC_NET_UNKNOWN: _ClassVar[SchematicNetKind]
    SCHEMATIC_NET_DIGITAL: _ClassVar[SchematicNetKind]
    SCHEMATIC_NET_ANALOG: _ClassVar[SchematicNetKind]
    SCHEMATIC_NET_BUS: _ClassVar[SchematicNetKind]
    SCHEMATIC_NET_PWM: _ClassVar[SchematicNetKind]
    SCHEMATIC_NET_SUPPLY: _ClassVar[SchematicNetKind]

class SchematicNetLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCHEMATIC_LEVEL_NONE: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_LOW: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_HIGH: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_TOGGLING: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_VALUE: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_TRAFFIC: _ClassVar[SchematicNetLevel]
    SCHEMATIC_LEVEL_FLOATING: _ClassVar[SchematicNetLevel]

class FuzzPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FUZZ_PHASE_IDLE: _ClassVar[FuzzPhase]
    FUZZ_PHASE_BUILDING: _ClassVar[FuzzPhase]
    FUZZ_PHASE_PLAYING: _ClassVar[FuzzPhase]
    FUZZ_PHASE_SEARCHING: _ClassVar[FuzzPhase]
    FUZZ_PHASE_DONE: _ClassVar[FuzzPhase]
    FUZZ_PHASE_FAILED: _ClassVar[FuzzPhase]

class FindingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FINDING_STATE_KNOWN: _ClassVar[FindingState]
    FINDING_STATE_NEW: _ClassVar[FindingState]
    FINDING_STATE_FIXED: _ClassVar[FindingState]
    FINDING_STATE_UNSURE: _ClassVar[FindingState]
    FINDING_STATE_UNREADABLE: _ClassVar[FindingState]

class ReplayPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REPLAY_PHASE_BUILDING: _ClassVar[ReplayPhase]
    REPLAY_PHASE_RESTARTING: _ClassVar[ReplayPhase]
    REPLAY_PHASE_HELD: _ClassVar[ReplayPhase]
    REPLAY_PHASE_FAILED: _ClassVar[ReplayPhase]
    REPLAY_PHASE_OVER: _ClassVar[ReplayPhase]
CONTRACT_VERSION_UNSPECIFIED: ContractVersion
CONTRACT_VERSION_CURRENT: ContractVersion
REFUSAL_NONE: Refusal
REFUSAL_LATE: Refusal
REFUSAL_UNKNOWN_TARGET: Refusal
REFUSAL_NOT_ACCEPTED: Refusal
REFUSAL_QUEUE_FULL: Refusal
REFUSAL_WRONG_EPOCH: Refusal
REFUSAL_INVALID: Refusal
REFUSAL_WRONG_MODE: Refusal
REFUSAL_OTHER: Refusal
REFUSAL_RESETTING: Refusal
TIME_PARAMETER_KIND_INTEGER: TimeParameterKind
TIME_PARAMETER_KIND_REAL: TimeParameterKind
TIME_MODEL_ORIGIN_DEFAULT: TimeModelOrigin
TIME_MODEL_ORIGIN_DEFINITION: TimeModelOrigin
TIME_MODEL_ORIGIN_COMMAND_LINE: TimeModelOrigin
TIME_MODEL_ORIGIN_RESTART: TimeModelOrigin
STARTED_BY_UNSPECIFIED: StartedBy
STARTED_BY_TERMINAL: StartedBy
STARTED_BY_WINDOW: StartedBy
STARTED_BY_TEST: StartedBy
CLIENT_KIND_UNSPECIFIED: ClientKind
CLIENT_KIND_WINDOW: ClientKind
CLIENT_KIND_TEST: ClientKind
CLIENT_KIND_SCRIPT: ClientKind
EDITION_FREE: Edition
EDITION_PRO: Edition
PRO_FEATURE_UNSPECIFIED: ProFeature
PRO_FEATURE_ARCHITECTURE: ProFeature
PRO_FEATURE_BOOTLOADER: ProFeature
PRO_FEATURE_RUN_FINDINGS: ProFeature
PRO_FEATURE_SCENARIOS: ProFeature
PRO_FEATURE_HARDWARE: ProFeature
PRO_FEATURE_BENCH: ProFeature
PRO_FEATURE_BREAKOUT_REAL_PORT: ProFeature
PRO_FEATURE_SCHEMATIC: ProFeature
PRO_FEATURE_CIRCUITS: ProFeature
PRO_FEATURE_FUZZING: ProFeature
CAPABILITY_UNSPECIFIED: Capability
CAPABILITY_PACED: Capability
CAPABILITY_JOBS: Capability
CAPABILITY_BUS_TIME: Capability
CAPABILITY_REPLY_RULES: Capability
CAPABILITY_DEVICE_ACTIONS: Capability
CAPABILITY_SOURCES: Capability
CAPABILITY_LINE_COUNTS: Capability
CAPABILITY_DEBUGGER: Capability
CAPABILITY_LEVELS: Capability
CAPABILITY_READ_BY_TIME: Capability
CAPABILITY_TRIGGERS: Capability
CAPABILITY_ARCHITECTURE: Capability
CAPABILITY_RESET: Capability
CAPABILITY_FLASH: Capability
CAPABILITY_BOOT: Capability
CAPABILITY_INTERRUPTS: Capability
CAPABILITY_DMA: Capability
CAPABILITY_DMA_GUARD: Capability
CAPABILITY_CHAINS: Capability
CAPABILITY_HARDWARE: Capability
CAPABILITY_BUS_WIRES: Capability
CAPABILITY_LANE_SUMMARY: Capability
CAPABILITY_PWM: Capability
CAPABILITY_PIN_MEASURE: Capability
CAPABILITY_GRAPH_EDGES: Capability
CAPABILITY_MOVING_GENERATORS: Capability
CAPABILITY_SIGNAL_LOGIC: Capability
CAPABILITY_PIN_DELAY: Capability
CAPABILITY_GRAPH_GROUPS: Capability
CAPABILITY_BOARD: Capability
CAPABILITY_SIGNAL_LIMITS: Capability
CAPABILITY_BENCH: Capability
CAPABILITY_BREAKOUTS: Capability
CAPABILITY_WATCH_FORMAT: Capability
CAPABILITY_FOOTPRINT: Capability
CAPABILITY_DEBUG_HALT: Capability
CAPABILITY_CALL_SITES: Capability
CAPABILITY_CONTENT_TRIGGERS: Capability
CAPABILITY_COUNTING_RESTART: Capability
CAPABILITY_CYCLES: Capability
CAPABILITY_BOARD_WRITES: Capability
CAPABILITY_BOARD_DEBUGGER: Capability
CAPABILITY_FAULT_ANALYSIS: Capability
CAPABILITY_PERIPHERAL_REGISTERS: Capability
CAPABILITY_RTT: Capability
CAPABILITY_BOARD_PARTS: Capability
CAPABILITY_BOARD_WIRING: Capability
CAPABILITY_SCHEMATIC: Capability
CAPABILITY_BENCH_UART: Capability
CAPABILITY_BENCH_PINS: Capability
CAPABILITY_BENCH_PAGE: Capability
CAPABILITY_BENCH_LOOSE: Capability
CAPABILITY_BENCH_BREAKOUTS: Capability
CAPABILITY_SIGNAL_FEEDBACK: Capability
CAPABILITY_OPEN_DRAIN: Capability
CAPABILITY_CIRCUITS: Capability
CAPABILITY_SWITCH_NETWORKS: Capability
CAPABILITY_SCENARIOS: Capability
CAPABILITY_DEVICE_REGISTERS: Capability
CAPABILITY_PWM_LEGS: Capability
CAPABILITY_PACKAGES: Capability
CAPABILITY_BUS_DECODE: Capability
CAPABILITY_BUS_ETHERNET: Capability
CAPABILITY_PWM_LEG_TRIGGERS: Capability
CAPABILITY_SCHEMATIC_VIEW: Capability
CAPABILITY_SCHEMATIC_LIVE: Capability
CAPABILITY_FUZZING: Capability
CAPABILITY_INPUT_FAULTS: Capability
CAPABILITY_CRASH_VIEW: Capability
SERVER_MODE_SIMULATION: ServerMode
SERVER_MODE_STATIC: ServerMode
SERVER_MODE_HARDWARE: ServerMode
CLOCK_MODE_HELD: ClockMode
CLOCK_MODE_PACED: ClockMode
CLOCK_MODE_MAX: ClockMode
EVENT_KIND_UNSPECIFIED: EventKind
EVENT_KIND_SAMPLE: EventKind
EVENT_KIND_PIN: EventKind
EVENT_KIND_EXCHANGE: EventKind
EVENT_KIND_CALL: EventKind
EVENT_KIND_COMMAND: EventKind
EVENT_KIND_JOB: EventKind
EVENT_KIND_FAULT: EventKind
EVENT_KIND_RUN: EventKind
EVENT_KIND_TRIGGER: EventKind
EVENT_KIND_RESET: EventKind
EVENT_KIND_FLASH: EventKind
EVENT_KIND_INTERRUPT: EventKind
EVENT_KIND_DMA: EventKind
EVENT_KIND_CHAIN: EventKind
EVENT_KIND_TASK: EventKind
EVENT_KIND_PWM: EventKind
EVENT_KIND_GRAPH_SWITCH: EventKind
EVENT_KIND_BREAKOUT: EventKind
EVENT_KIND_RTT: EventKind
EVENT_KIND_SWITCHING: EventKind
INTERRUPT_EVENT_PENDING: InterruptEventKind
INTERRUPT_EVENT_ENTERED: InterruptEventKind
INTERRUPT_EVENT_LEFT: InterruptEventKind
INTERRUPT_EVENT_LOST: InterruptEventKind
INTERRUPT_EVENT_LOCKED: InterruptEventKind
INTERRUPT_EVENT_STORM: InterruptEventKind
INTERRUPT_EVENT_RAN: InterruptEventKind
DMA_EVENT_START: DmaEventKind
DMA_EVENT_HALF: DmaEventKind
DMA_EVENT_COMPLETE: DmaEventKind
DMA_EVENT_IDLE: DmaEventKind
DMA_EVENT_STOPPED: DmaEventKind
DMA_EVENT_OVERRUN: DmaEventKind
DMA_EVENT_ACCESS: DmaEventKind
DMA_EVENT_UNCLAIMED: DmaEventKind
DMA_EVENT_GUARD_OFF: DmaEventKind
DMA_EVENT_GUARD_SHARED: DmaEventKind
DMA_ACCESS_UNSPECIFIED: DmaAccess
DMA_ACCESS_UNWRITTEN: DmaAccess
DMA_ACCESS_UNANNOUNCED: DmaAccess
DMA_ACCESS_CONFLICT: DmaAccess
DMA_ACCESS_OVERWRITE: DmaAccess
DMA_GUARD_OFF_UNSPECIFIED: DmaGuardOff
DMA_GUARD_OFF_BUDGET: DmaGuardOff
DMA_GUARD_OFF_DEBUGGER: DmaGuardOff
DMA_GUARD_OFF_STACK: DmaGuardOff
DMA_GUARD_OFF_UNAVAILABLE: DmaGuardOff
FLASH_MARK_UNSPECIFIED: FlashMarkKind
FLASH_MARK_WRITE: FlashMarkKind
FLASH_MARK_ERASE: FlashMarkKind
FLASH_MARK_VIOLATION: FlashMarkKind
FLASH_MARK_CUT: FlashMarkKind
CHANGE_SOURCE_UNSPECIFIED: ChangeSource
CHANGE_SOURCE_FIRMWARE: ChangeSource
CHANGE_SOURCE_CLIENT: ChangeSource
RESET_CAUSE_UNSPECIFIED: ResetCause
RESET_CAUSE_POWER_ON: ResetCause
RESET_CAUSE_SOFTWARE: ResetCause
RESET_CAUSE_WATCHDOG: ResetCause
RESET_CAUSE_PIN: ResetCause
RESET_CAUSE_BROWN_OUT: ResetCause
LIFE_END_REASON_UNSPECIFIED: LifeEndReason
LIFE_END_REASON_RESET: LifeEndReason
LIFE_END_REASON_JUMP: LifeEndReason
LIFE_END_REASON_POWER_CUT: LifeEndReason
LIFE_END_REASON_FAULT: LifeEndReason
ENTERED_BY_UNSPECIFIED: EnteredBy
ENTERED_BY_RESET: EnteredBy
ENTERED_BY_JUMP: EnteredBy
ENTERED_BY_POWER_ON: EnteredBy
LOSS_REASON_UNSPECIFIED: LossReason
LOSS_REASON_RING_FULL: LossReason
LOSS_REASON_CLIENT_TOO_SLOW: LossReason
LOSS_REASON_RETENTION: LossReason
ETHERNET_LOSS_NONE: EthernetLoss
ETHERNET_LOSS_LINK_DOWN: EthernetLoss
ETHERNET_LOSS_BUFFER_TOO_SHORT: EthernetLoss
ETHERNET_LOSS_QUEUE_FULL: EthernetLoss
DIRECTION_UNSPECIFIED: Direction
DIRECTION_OUTBOUND: Direction
DIRECTION_INBOUND: Direction
SOURCE_FIRMWARE: Source
SOURCE_CLIENT: Source
SOURCE_JOB: Source
SOURCE_RULE: Source
SOURCE_COMPONENT: Source
SOURCE_CHAIN: Source
SOURCE_GRAPH: Source
SOURCE_LINK: Source
SOURCE_HOST: Source
TRIGGER_MODE_SINGLE: TriggerMode
TRIGGER_MODE_NORMAL: TriggerMode
EDGE_RISE: EdgePolarity
EDGE_FALL: EdgePolarity
EDGE_ANY: EdgePolarity
CMP_EQ: Comparison
CMP_NE: Comparison
CMP_LT: Comparison
CMP_LE: Comparison
CMP_GT: Comparison
CMP_GE: Comparison
PWM_TEST_DUTY: PwmTest
PWM_TEST_ENABLED: PwmTest
PWM_TEST_DISABLED: PwmTest
EXCHANGE_UNIT_UNSPECIFIED: ExchangeUnit
EXCHANGE_UNIT_BYTE: ExchangeUnit
EXCHANGE_UNIT_WRITE: ExchangeUnit
EXCHANGE_UNIT_LINE: ExchangeUnit
EXCHANGE_UNIT_FRAME: ExchangeUnit
EXCHANGE_UNIT_TRANSACTION: ExchangeUnit
FAULT_KIND_NONE: FaultKind
FAULT_KIND_HARD: FaultKind
FAULT_KIND_MEM_MANAGE: FaultKind
FAULT_KIND_BUS: FaultKind
FAULT_KIND_USAGE: FaultKind
FAULT_KIND_SECURE: FaultKind
FAULT_KIND_LOCKUP: FaultKind
RTT_UP: RttDirection
RTT_DOWN: RttDirection
CORE_STATE_UNSPECIFIED: CoreState
CORE_STATE_RUNNING: CoreState
CORE_STATE_HALTED: CoreState
CORE_STATE_RESET: CoreState
CORE_STATE_LOCKED_UP: CoreState
CORE_STATE_DETACHED: CoreState
HEADER_STATE_UNSPECIFIED: HeaderState
HEADER_STATE_EMPTY: HeaderState
HEADER_STATE_VALID: HeaderState
HEADER_STATE_BROKEN: HeaderState
HEADER_STATE_UNKNOWN_IMAGE: HeaderState
HEADER_STATE_NO_HEADER: HeaderState
FLASH_ACTIVITY_ANY: FlashActivity
FLASH_ACTIVITY_WRITE: FlashActivity
FLASH_ACTIVITY_ERASE: FlashActivity
INPUT_FAULT_NONE: InputFaultKind
INPUT_FAULT_STUCK: InputFaultKind
INPUT_FAULT_SHORT_TO_GROUND: InputFaultKind
INPUT_FAULT_SHORT_TO_SUPPLY: InputFaultKind
INPUT_FAULT_OPEN: InputFaultKind
BUS_DECODER_DIRECTION_UNSPECIFIED: BusDecoderDirection
BUS_DECODER_DIRECTION_SENT: BusDecoderDirection
BUS_DECODER_DIRECTION_RECEIVED: BusDecoderDirection
BUS_DECODER_DIRECTION_BOTH: BusDecoderDirection
BUS_DECODER_STATE_UNSPECIFIED: BusDecoderState
BUS_DECODER_STATE_DECODES: BusDecoderState
BUS_DECODER_STATE_FAILED: BusDecoderState
BUS_DECODER_STATE_FILE_CHANGED: BusDecoderState
PIN_PULL_NONE: PinPull
PIN_PULL_UP: PinPull
PIN_PULL_DOWN: PinPull
WATCH_FORMAT_NATURAL: WatchFormat
WATCH_FORMAT_DECIMAL: WatchFormat
WATCH_FORMAT_HEX: WatchFormat
WATCH_FORMAT_BINARY: WatchFormat
WATCH_FORMAT_CHAR: WatchFormat
BUDGET_NONE: BudgetState
BUDGET_OK: BudgetState
BUDGET_NEAR: BudgetState
BUDGET_OVER: BudgetState
BUDGET_FULL: BudgetState
SECTION_OTHER: SectionKind
SECTION_TEXT: SectionKind
SECTION_RODATA: SectionKind
SECTION_DATA: SectionKind
SECTION_BSS: SectionKind
SECTION_STACK_HEAP: SectionKind
WIRE_FIELD_UNSPECIFIED: WireFieldKind
WIRE_FIELD_SOF: WireFieldKind
WIRE_FIELD_ID: WireFieldKind
WIRE_FIELD_RTR: WireFieldKind
WIRE_FIELD_IDE: WireFieldKind
WIRE_FIELD_DLC: WireFieldKind
WIRE_FIELD_DATA: WireFieldKind
WIRE_FIELD_CRC: WireFieldKind
WIRE_FIELD_ACK: WireFieldKind
WIRE_FIELD_EOF: WireFieldKind
WIRE_FIELD_SRR: WireFieldKind
WIRE_FIELD_RESERVED: WireFieldKind
WIRE_FIELD_DELIMITER: WireFieldKind
WIRE_FIELD_INTERMISSION: WireFieldKind
WIRE_FIELD_STUFF: WireFieldKind
WIRE_FIELD_ERROR_FLAG: WireFieldKind
WIRE_FIELD_START: WireFieldKind
WIRE_FIELD_STOP: WireFieldKind
SOURCE_STATE_AS_BUILT: SourceState
SOURCE_STATE_CHANGED: SourceState
SOURCE_STATE_MISSING: SourceState
SOURCE_STATE_UNKEPT: SourceState
SOURCE_STATE_ON_DISK: SourceState
SYMBOL_KIND_UNSPECIFIED: SymbolKind
SYMBOL_KIND_FUNCTION: SymbolKind
SYMBOL_KIND_ADAPTER_CALL: SymbolKind
SYMBOL_KIND_GLOBAL_VARIABLE: SymbolKind
SYMBOL_KIND_STATIC_VARIABLE: SymbolKind
SYMBOL_KIND_LOCAL_VARIABLE: SymbolKind
SYMBOL_KIND_PARAMETER: SymbolKind
SYMBOL_KIND_FIELD: SymbolKind
SYMBOL_KIND_MACRO: SymbolKind
SYMBOL_KIND_ENUM_CONSTANT: SymbolKind
SYMBOL_KIND_TYPE: SymbolKind
WATCHPOINT_WRITE: WatchpointAccess
WATCHPOINT_READ: WatchpointAccess
WATCHPOINT_ACCESS: WatchpointAccess
HALT_NONE: HaltKind
HALT_REQUEST: HaltKind
HALT_BREAKPOINT: HaltKind
HALT_WATCHPOINT: HaltKind
HALT_STEP: HaltKind
HALT_LOOP_STEP: HaltKind
HALT_RUN_TO: HaltKind
HALT_TRIGGER: HaltKind
HALT_TIME_LIMIT: HaltKind
HALT_IMAGE_BREAK: HaltKind
HALT_FAULT: HaltKind
HALT_HANG: HaltKind
HALT_BENCH: HaltKind
HALT_CRASH: HaltKind
PACKAGES_STATE_NONE: PackagesState
PACKAGES_STATE_FITS: PackagesState
PACKAGES_STATE_LOCK_MISSING: PackagesState
PACKAGES_STATE_LOCK_STALE: PackagesState
PACKAGES_STATE_LOCK_UNREADABLE: PackagesState
PACKAGES_STATE_NOT_FETCHED: PackagesState
PACKAGES_STATE_CHANGED: PackagesState
PACKAGES_STATE_UNUSABLE: PackagesState
RESTART_PHASE_RUNNING: RestartPhase
RESTART_PHASE_BUILDING: RestartPhase
RESTART_PHASE_RESTARTING: RestartPhase
TIER_GOOD: Tier
TIER_NOTICEABLE: Tier
TIER_CRITICAL: Tier
EDGE_WEIGHTS_PLACES: EdgeWeights
EDGE_WEIGHTS_RUN_CALLS: EdgeWeights
EDGE_RUN_UNKNOWN: EdgeRun
EDGE_RUN_TAKEN: EdgeRun
EDGE_RUN_NOT_TAKEN: EdgeRun
EDGE_RUN_CALLER_NEVER_RAN: EdgeRun
EDGE_RUN_ONLY_AT_RUN: EdgeRun
FINDING_EVIDENCE_STATIC: FindingEvidence
FINDING_EVIDENCE_BOTH_RAN: FindingEvidence
FINDING_EVIDENCE_INTERRUPTED: FindingEvidence
FINDING_EVIDENCE_NO_POINT: FindingEvidence
CONTEXT_KIND_MAIN: ContextKind
CONTEXT_KIND_ISR: ContextKind
CONTEXT_KIND_STARTUP: ContextKind
CONTEXT_KIND_TASK: ContextKind
ISR_ORIGIN_UNSPECIFIED: IsrOrigin
ISR_ORIGIN_CONTRACT: IsrOrigin
ISR_ORIGIN_VECTOR_TABLE: IsrOrigin
ISR_ORIGIN_ATTRIBUTE: IsrOrigin
ISR_ORIGIN_RULES: IsrOrigin
FRAME_BYTES_NONE: FrameBytes
FRAME_BYTES_TARGET: FrameBytes
FRAME_BYTES_HOST_SU: FrameBytes
FRAME_BYTES_HOST_MEASURED: FrameBytes
MODULE_USAGE_STATE_NOT_COUNTED: ModuleUsageState
MODULE_USAGE_STATE_NEVER_RAN: ModuleUsageState
MODULE_USAGE_STATE_USED: ModuleUsageState
MODULE_USAGE_STATE_NOTHING_PUBLIC: ModuleUsageState
MEMBER_ACCESS_PUBLIC: MemberAccess
MEMBER_ACCESS_PROTECTED: MemberAccess
MEMBER_ACCESS_PRIVATE: MemberAccess
CARD_TYPE_KIND_STRUCT: CardTypeKind
CARD_TYPE_KIND_UNION: CardTypeKind
CARD_TYPE_KIND_CLASS: CardTypeKind
CARD_TYPE_KIND_INTERFACE: CardTypeKind
NESTING_KIND_NONE: NestingKind
NESTING_KIND_INSIDE: NestingKind
NESTING_KIND_ALSO_OUTSIDE: NestingKind
NESTING_KIND_SEVERAL_PARENTS: NestingKind
INNER_ENTRY_KIND_RESET: InnerEntryKind
INNER_ENTRY_KIND_RESUME: InnerEntryKind
INNER_ENTRY_KIND_RESET_ON_EXIT: InnerEntryKind
TRANSITION_ORIGIN_STATE: TransitionOrigin
TRANSITION_ORIGIN_ANY: TransitionOrigin
TRANSITION_ORIGIN_INIT: TransitionOrigin
TRANSITION_ORIGIN_PARENT_ENTRY: TransitionOrigin
TRANSITION_EVIDENCE_CODE: TransitionEvidence
TRANSITION_EVIDENCE_BETWEEN_PASSES: TransitionEvidence
TRANSITION_EVIDENCE_NOT_IN_CODE: TransitionEvidence
TRANSITION_EVIDENCE_OUTSIDE_PARENT: TransitionEvidence
LIFELINE_GROUPING_MODULES: LifelineGrouping
LIFELINE_GROUPING_CLASSES: LifelineGrouping
LIFELINE_KIND_MODULE: LifelineKind
LIFELINE_KIND_EXTERNAL: LifelineKind
LIFELINE_KIND_DEVICE: LifelineKind
LIFELINE_KIND_ISR: LifelineKind
LIFELINE_KIND_CLASS: LifelineKind
FRAGMENT_KIND_LOOP: FragmentKind
FRAGMENT_KIND_ALT: FragmentKind
FRAGMENT_KIND_OPT: FragmentKind
FRAGMENT_KIND_REF: FragmentKind
MESSAGE_KIND_CALL: MessageKind
MESSAGE_KIND_RETURN: MessageKind
MESSAGE_KIND_FOUND: MessageKind
MESSAGE_KIND_HAL: MessageKind
MESSAGE_KIND_BUS: MessageKind
EVENT_RECORDING_OFF: EventRecordingMode
EVENT_RECORDING_SUMMARY: EventRecordingMode
EVENT_RECORDING_DETAILED: EventRecordingMode
DMA_GUARD_OFF: DmaGuard
DMA_GUARD_PRECISE: DmaGuard
DMA_GUARD_COARSE: DmaGuard
DMA_GUARD_DOWNGRADED: DmaGuard
DMA_GUARD_UNAVAILABLE: DmaGuard
DMA_GUARD_DEBUGGER: DmaGuard
DMA_GUARD_STACK: DmaGuard
DMA_GUARD_LOCKED: DmaGuard
RACE_STRATEGY_ROUND_ROBIN: RaceStrategy
DBC_VALUE_TYPE_INTEGER: DbcValueType
DBC_VALUE_TYPE_FLOAT32: DbcValueType
DBC_VALUE_TYPE_FLOAT64: DbcValueType
SWITCH_REASON_UNSPECIFIED: SwitchReason
SWITCH_REASON_YIELD: SwitchReason
SWITCH_REASON_BLOCK: SwitchReason
SWITCH_REASON_TICK: SwitchReason
SWITCH_REASON_ISR: SwitchReason
SWITCH_REASON_RACE: SwitchReason
SWITCH_REASON_START: SwitchReason
TASK_STATE_UNSPECIFIED: TaskState
TASK_STATE_RUNNING: TaskState
TASK_STATE_READY: TaskState
TASK_STATE_BLOCKED: TaskState
TASK_STATE_SUSPENDED: TaskState
TASK_STATE_DELETED: TaskState
LANE_EVENT_DEFAULT: LaneEvent
LANE_EVENT_RISING: LaneEvent
LANE_EVENT_FALLING: LaneEvent
LANE_EVENT_ANY_EDGE: LaneEvent
PWM_ALIGNMENT_EDGE: PwmAlignment
PWM_ALIGNMENT_CENTER: PwmAlignment
PWM_POLARITY_ACTIVE_HIGH: PwmPolarity
PWM_POLARITY_ACTIVE_LOW: PwmPolarity
PWM_LEG_STATE_UNSPECIFIED: PwmLegState
PWM_LEG_STATE_CHOP: PwmLegState
PWM_LEG_STATE_CHOP_HIGH: PwmLegState
PWM_LEG_STATE_HIGH: PwmLegState
PWM_LEG_STATE_LOW: PwmLegState
PWM_LEG_STATE_OFF: PwmLegState
BOARD_SOURCE_RUNTIME: BoardSource
BOARD_SOURCE_FILES: BoardSource
PART_ORIGIN_NONE: PartOrigin
PART_ORIGIN_GRAPH: PartOrigin
PART_ORIGIN_SCHEMATIC: PartOrigin
JOIN_KIND_CAN: JoinKind
JOIN_KIND_UART: JoinKind
JOIN_KIND_PIN: JoinKind
BENCH_MODE_EXACT: BenchMode
BENCH_MODE_LOOSE: BenchMode
BENCH_PHASE_ALONE: BenchPhase
BENCH_PHASE_JOINING: BenchPhase
BENCH_PHASE_ON_BENCH: BenchPhase
BENCH_PHASE_LEAVING: BenchPhase
BREAKOUT_KIND_UNSPECIFIED: BreakoutKind
BREAKOUT_KIND_COM: BreakoutKind
BREAKOUT_KIND_TCP: BreakoutKind
BREAKOUT_KIND_PTY: BreakoutKind
BREAKOUT_KIND_SOCKETCAND: BreakoutKind
BREAKOUT_KIND_TRANSPORT: BreakoutKind
BREAKOUT_KIND_SOCKETCAN: BreakoutKind
BREAKOUT_KIND_UDP: BreakoutKind
BREAKOUT_PROTOCOL_RAW: BreakoutProtocol
BREAKOUT_PROTOCOL_SLCAN: BreakoutProtocol
BREAKOUT_OVERFLOW_HOLD: BreakoutOverflow
BREAKOUT_OVERFLOW_DROP: BreakoutOverflow
BREAKOUT_ORIGIN_CLIENT: BreakoutOrigin
BREAKOUT_ORIGIN_LOOPER_TOML: BreakoutOrigin
BREAKOUT_ORIGIN_BOARD_CODE: BreakoutOrigin
CIRCUIT_PART_GIVEN: CircuitPartClass
CIRCUIT_PART_PARAMETER: CircuitPartClass
CIRCUIT_PART_ASSUMED: CircuitPartClass
CIRCUIT_PART_LEFT_OUT: CircuitPartClass
CIRCUIT_PART_MISSING: CircuitPartClass
CIRCUIT_NET_ROLE_INNER: CircuitNetRole
CIRCUIT_NET_ROLE_GROUND: CircuitNetRole
CIRCUIT_NET_ROLE_SUPPLY: CircuitNetRole
CIRCUIT_NET_ROLE_INPUT: CircuitNetRole
CIRCUIT_NET_ROLE_OUTPUT: CircuitNetRole
SWITCHING_FAULT_NONE: SwitchingFaultKind
SWITCHING_FAULT_STUCK_CLOSED: SwitchingFaultKind
SWITCHING_FAULT_STUCK_OPEN: SwitchingFaultKind
SWITCHING_FAULT_CONTROL_DEAD: SwitchingFaultKind
SWITCHING_FAULT_BOUNCING: SwitchingFaultKind
CONTACT_FORM_UNSPECIFIED: ContactForm
CONTACT_FORM_NO: ContactForm
CONTACT_FORM_NC: ContactForm
CONTACT_FORM_CO: ContactForm
CONTACT_STATE_OPEN: ContactState
CONTACT_STATE_CLOSED: ContactState
CONTACT_STATE_MOVING: ContactState
CONTACT_STATE_BOUNCING: ContactState
SWITCHING_FINDING_UNSPECIFIED: SwitchingFindingKind
SWITCHING_FINDING_RULE: SwitchingFindingKind
SWITCHING_FINDING_TIMING_RULE: SwitchingFindingKind
SWITCHING_FINDING_SHORT: SwitchingFindingKind
SWITCHING_FINDING_BUDGET: SwitchingFindingKind
SWITCHING_FINDING_SCHEMATIC: SwitchingFindingKind
SWITCHING_CHECK_PATH_CONNECTED: SwitchingCheckKind
SWITCHING_CHECK_PATH_NEVER_CONNECTED: SwitchingCheckKind
SWITCHING_CHECK_NO_RULE_BROKEN: SwitchingCheckKind
SWITCHING_CHECK_BREAK_BEFORE_MAKE: SwitchingCheckKind
SWITCHING_CHECK_WITHIN_BUDGET: SwitchingCheckKind
RUN_VERDICT_UNSPECIFIED: RunVerdict
RUN_VERDICT_PASSED: RunVerdict
RUN_VERDICT_FAILED: RunVerdict
RUN_VERDICT_ERROR: RunVerdict
RUN_VERDICT_STOPPED: RunVerdict
REPORT_FORMAT_HTML: ReportFormat
REPORT_FORMAT_JSON: ReportFormat
REPORT_FORMAT_JUNIT: ReportFormat
SCENARIO_TEXT_FILE: ScenarioTextKind
SCENARIO_TEXT_PYTEST: ScenarioTextKind
SCHEMATIC_ROLE_SYMBOL: SchematicRole
SCHEMATIC_ROLE_PIN: SchematicRole
SCHEMATIC_ROLE_FIELD: SchematicRole
SCHEMATIC_ROLE_LABEL: SchematicRole
SCHEMATIC_ROLE_SHEET: SchematicRole
SCHEMATIC_ROLE_GRAPHIC: SchematicRole
SCHEMATIC_ROLE_NO_CONNECT: SchematicRole
SCHEMATIC_ROLE_JUNCTION: SchematicRole
SCHEMATIC_ANCHOR_MIDDLE: SchematicAnchor
SCHEMATIC_ANCHOR_START: SchematicAnchor
SCHEMATIC_ANCHOR_END: SchematicAnchor
SCHEMATIC_NET_UNKNOWN: SchematicNetKind
SCHEMATIC_NET_DIGITAL: SchematicNetKind
SCHEMATIC_NET_ANALOG: SchematicNetKind
SCHEMATIC_NET_BUS: SchematicNetKind
SCHEMATIC_NET_PWM: SchematicNetKind
SCHEMATIC_NET_SUPPLY: SchematicNetKind
SCHEMATIC_LEVEL_NONE: SchematicNetLevel
SCHEMATIC_LEVEL_LOW: SchematicNetLevel
SCHEMATIC_LEVEL_HIGH: SchematicNetLevel
SCHEMATIC_LEVEL_TOGGLING: SchematicNetLevel
SCHEMATIC_LEVEL_VALUE: SchematicNetLevel
SCHEMATIC_LEVEL_TRAFFIC: SchematicNetLevel
SCHEMATIC_LEVEL_FLOATING: SchematicNetLevel
FUZZ_PHASE_IDLE: FuzzPhase
FUZZ_PHASE_BUILDING: FuzzPhase
FUZZ_PHASE_PLAYING: FuzzPhase
FUZZ_PHASE_SEARCHING: FuzzPhase
FUZZ_PHASE_DONE: FuzzPhase
FUZZ_PHASE_FAILED: FuzzPhase
FINDING_STATE_KNOWN: FindingState
FINDING_STATE_NEW: FindingState
FINDING_STATE_FIXED: FindingState
FINDING_STATE_UNSURE: FindingState
FINDING_STATE_UNREADABLE: FindingState
REPLAY_PHASE_BUILDING: ReplayPhase
REPLAY_PHASE_RESTARTING: ReplayPhase
REPLAY_PHASE_HELD: ReplayPhase
REPLAY_PHASE_FAILED: ReplayPhase
REPLAY_PHASE_OVER: ReplayPhase

class Empty(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ImageScope(_message.Message):
    __slots__ = ("image",)
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    image: str
    def __init__(self, image: _Optional[str] = ...) -> None: ...

class Ack(_message.Message):
    __slots__ = ("command_seq", "applied_at_us", "pending", "epoch", "refusal", "refusal_text", "late_by_us")
    COMMAND_SEQ_FIELD_NUMBER: _ClassVar[int]
    APPLIED_AT_US_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    LATE_BY_US_FIELD_NUMBER: _ClassVar[int]
    command_seq: int
    applied_at_us: int
    pending: bool
    epoch: int
    refusal: Refusal
    refusal_text: str
    late_by_us: int
    def __init__(self, command_seq: _Optional[int] = ..., applied_at_us: _Optional[int] = ..., pending: _Optional[bool] = ..., epoch: _Optional[int] = ..., refusal: _Optional[_Union[Refusal, str]] = ..., refusal_text: _Optional[str] = ..., late_by_us: _Optional[int] = ...) -> None: ...

class When(_message.Message):
    __slots__ = ("at_us", "after_us", "allow_late")
    AT_US_FIELD_NUMBER: _ClassVar[int]
    AFTER_US_FIELD_NUMBER: _ClassVar[int]
    ALLOW_LATE_FIELD_NUMBER: _ClassVar[int]
    at_us: int
    after_us: int
    allow_late: bool
    def __init__(self, at_us: _Optional[int] = ..., after_us: _Optional[int] = ..., allow_late: _Optional[bool] = ...) -> None: ...

class Description(_message.Message):
    __slots__ = ("contract_version", "firmware_name", "reads_the_build", "definition_path", "capabilities", "retention_us", "max_events_per_batch", "mode", "mode_text", "input_text", "license", "refused_calls", "server_id", "instance_id", "started_at_unix_ms", "started_text", "started_by", "owner_pid", "started_by_text", "started_by_short_text", "lifetime_text", "clients", "clients_text", "clients_short_text", "mode_short_text", "definition_text", "host_text", "server_version_text", "compatible", "compatibility_text", "token_required", "tls", "certificate_sha256", "public_address", "time_models", "window_project", "view_notes")
    CONTRACT_VERSION_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_NAME_FIELD_NUMBER: _ClassVar[int]
    READS_THE_BUILD_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_PATH_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    RETENTION_US_FIELD_NUMBER: _ClassVar[int]
    MAX_EVENTS_PER_BATCH_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    MODE_TEXT_FIELD_NUMBER: _ClassVar[int]
    INPUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    LICENSE_FIELD_NUMBER: _ClassVar[int]
    REFUSED_CALLS_FIELD_NUMBER: _ClassVar[int]
    SERVER_ID_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_UNIX_MS_FIELD_NUMBER: _ClassVar[int]
    STARTED_TEXT_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    OWNER_PID_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    LIFETIME_TEXT_FIELD_NUMBER: _ClassVar[int]
    CLIENTS_FIELD_NUMBER: _ClassVar[int]
    CLIENTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    CLIENTS_SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    MODE_SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_TEXT_FIELD_NUMBER: _ClassVar[int]
    SERVER_VERSION_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMPATIBLE_FIELD_NUMBER: _ClassVar[int]
    COMPATIBILITY_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOKEN_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    TLS_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATE_SHA256_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TIME_MODELS_FIELD_NUMBER: _ClassVar[int]
    WINDOW_PROJECT_FIELD_NUMBER: _ClassVar[int]
    VIEW_NOTES_FIELD_NUMBER: _ClassVar[int]
    contract_version: ContractVersion
    firmware_name: str
    reads_the_build: bool
    definition_path: str
    capabilities: _containers.RepeatedScalarFieldContainer[Capability]
    retention_us: int
    max_events_per_batch: int
    mode: ServerMode
    mode_text: str
    input_text: str
    license: LicenseView
    refused_calls: _containers.RepeatedCompositeFieldContainer[RefusedCall]
    server_id: str
    instance_id: str
    started_at_unix_ms: int
    started_text: str
    started_by: StartedBy
    owner_pid: int
    started_by_text: str
    started_by_short_text: str
    lifetime_text: str
    clients: int
    clients_text: str
    clients_short_text: str
    mode_short_text: str
    definition_text: str
    host_text: str
    server_version_text: str
    compatible: bool
    compatibility_text: str
    token_required: bool
    tls: bool
    certificate_sha256: str
    public_address: str
    time_models: _containers.RepeatedCompositeFieldContainer[TimeModelView]
    window_project: WindowProjectView
    view_notes: _containers.RepeatedCompositeFieldContainer[ViewNote]
    def __init__(self, contract_version: _Optional[_Union[ContractVersion, str]] = ..., firmware_name: _Optional[str] = ..., reads_the_build: _Optional[bool] = ..., definition_path: _Optional[str] = ..., capabilities: _Optional[_Iterable[_Union[Capability, str]]] = ..., retention_us: _Optional[int] = ..., max_events_per_batch: _Optional[int] = ..., mode: _Optional[_Union[ServerMode, str]] = ..., mode_text: _Optional[str] = ..., input_text: _Optional[str] = ..., license: _Optional[_Union[LicenseView, _Mapping]] = ..., refused_calls: _Optional[_Iterable[_Union[RefusedCall, _Mapping]]] = ..., server_id: _Optional[str] = ..., instance_id: _Optional[str] = ..., started_at_unix_ms: _Optional[int] = ..., started_text: _Optional[str] = ..., started_by: _Optional[_Union[StartedBy, str]] = ..., owner_pid: _Optional[int] = ..., started_by_text: _Optional[str] = ..., started_by_short_text: _Optional[str] = ..., lifetime_text: _Optional[str] = ..., clients: _Optional[int] = ..., clients_text: _Optional[str] = ..., clients_short_text: _Optional[str] = ..., mode_short_text: _Optional[str] = ..., definition_text: _Optional[str] = ..., host_text: _Optional[str] = ..., server_version_text: _Optional[str] = ..., compatible: _Optional[bool] = ..., compatibility_text: _Optional[str] = ..., token_required: _Optional[bool] = ..., tls: _Optional[bool] = ..., certificate_sha256: _Optional[str] = ..., public_address: _Optional[str] = ..., time_models: _Optional[_Iterable[_Union[TimeModelView, _Mapping]]] = ..., window_project: _Optional[_Union[WindowProjectView, _Mapping]] = ..., view_notes: _Optional[_Iterable[_Union[ViewNote, _Mapping]]] = ...) -> None: ...

class ViewNote(_message.Message):
    __slots__ = ("view", "present", "text")
    VIEW_FIELD_NUMBER: _ClassVar[int]
    PRESENT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    view: str
    present: bool
    text: str
    def __init__(self, view: _Optional[str] = ..., present: _Optional[bool] = ..., text: _Optional[str] = ...) -> None: ...

class WindowProjectView(_message.Message):
    __slots__ = ("path", "candidates", "problem_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    candidates: _containers.RepeatedScalarFieldContainer[str]
    problem_text: str
    def __init__(self, path: _Optional[str] = ..., candidates: _Optional[_Iterable[str]] = ..., problem_text: _Optional[str] = ...) -> None: ...

class TimeModelView(_message.Message):
    __slots__ = ("name", "description_text", "source_text", "source_path", "built_in", "parameters", "problem_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PATH_FIELD_NUMBER: _ClassVar[int]
    BUILT_IN_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    description_text: str
    source_text: str
    source_path: str
    built_in: bool
    parameters: _containers.RepeatedCompositeFieldContainer[TimeModelParameterView]
    problem_text: str
    def __init__(self, name: _Optional[str] = ..., description_text: _Optional[str] = ..., source_text: _Optional[str] = ..., source_path: _Optional[str] = ..., built_in: _Optional[bool] = ..., parameters: _Optional[_Iterable[_Union[TimeModelParameterView, _Mapping]]] = ..., problem_text: _Optional[str] = ...) -> None: ...

class TimeModelParameterView(_message.Message):
    __slots__ = ("name", "title_text", "description_text", "unit", "kind", "default_value", "default_text", "lowest", "highest", "range_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    RANGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    title_text: str
    description_text: str
    unit: str
    kind: TimeParameterKind
    default_value: float
    default_text: str
    lowest: float
    highest: float
    range_text: str
    def __init__(self, name: _Optional[str] = ..., title_text: _Optional[str] = ..., description_text: _Optional[str] = ..., unit: _Optional[str] = ..., kind: _Optional[_Union[TimeParameterKind, str]] = ..., default_value: _Optional[float] = ..., default_text: _Optional[str] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ..., range_text: _Optional[str] = ...) -> None: ...

class TimeParameterValue(_message.Message):
    __slots__ = ("name", "value", "value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    value_text: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class TimeModelState(_message.Message):
    __slots__ = ("name", "short_text", "summary_text", "parameters", "origin", "origin_text", "definition_short_text", "pass_text", "toml_text", "computing_takes_time")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    PASS_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMPUTING_TAKES_TIME_FIELD_NUMBER: _ClassVar[int]
    name: str
    short_text: str
    summary_text: str
    parameters: _containers.RepeatedCompositeFieldContainer[TimeParameterValue]
    origin: TimeModelOrigin
    origin_text: str
    definition_short_text: str
    pass_text: str
    toml_text: str
    computing_takes_time: bool
    def __init__(self, name: _Optional[str] = ..., short_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., parameters: _Optional[_Iterable[_Union[TimeParameterValue, _Mapping]]] = ..., origin: _Optional[_Union[TimeModelOrigin, str]] = ..., origin_text: _Optional[str] = ..., definition_short_text: _Optional[str] = ..., pass_text: _Optional[str] = ..., toml_text: _Optional[str] = ..., computing_takes_time: _Optional[bool] = ...) -> None: ...

class TimeModelChoice(_message.Message):
    __slots__ = ("name", "parameters", "from_definition")
    class ParametersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    FROM_DEFINITION_FIELD_NUMBER: _ClassVar[int]
    name: str
    parameters: _containers.ScalarMap[str, float]
    from_definition: bool
    def __init__(self, name: _Optional[str] = ..., parameters: _Optional[_Mapping[str, float]] = ..., from_definition: _Optional[bool] = ...) -> None: ...

class DescribeRequest(_message.Message):
    __slots__ = ("client_contract_version", "client_name", "client_kind")
    CLIENT_CONTRACT_VERSION_FIELD_NUMBER: _ClassVar[int]
    CLIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    CLIENT_KIND_FIELD_NUMBER: _ClassVar[int]
    client_contract_version: ContractVersion
    client_name: str
    client_kind: ClientKind
    def __init__(self, client_contract_version: _Optional[_Union[ContractVersion, str]] = ..., client_name: _Optional[str] = ..., client_kind: _Optional[_Union[ClientKind, str]] = ...) -> None: ...

class PairRequest(_message.Message):
    __slots__ = ("code", "client_name")
    CODE_FIELD_NUMBER: _ClassVar[int]
    CLIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    code: str
    client_name: str
    def __init__(self, code: _Optional[str] = ..., client_name: _Optional[str] = ...) -> None: ...

class PairView(_message.Message):
    __slots__ = ("paired", "token", "text", "tries_left")
    PAIRED_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TRIES_LEFT_FIELD_NUMBER: _ClassVar[int]
    paired: bool
    token: str
    text: str
    tries_left: int
    def __init__(self, paired: _Optional[bool] = ..., token: _Optional[str] = ..., text: _Optional[str] = ..., tries_left: _Optional[int] = ...) -> None: ...

class RefusedCall(_message.Message):
    __slots__ = ("rpc", "text")
    RPC_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    rpc: str
    text: str
    def __init__(self, rpc: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class LicenseView(_message.Message):
    __slots__ = ("edition", "unlocked", "licensee", "expires_text", "source_text", "note", "install_path", "parts")
    EDITION_FIELD_NUMBER: _ClassVar[int]
    UNLOCKED_FIELD_NUMBER: _ClassVar[int]
    LICENSEE_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    INSTALL_PATH_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    edition: Edition
    unlocked: _containers.RepeatedScalarFieldContainer[ProFeature]
    licensee: str
    expires_text: str
    source_text: str
    note: str
    install_path: str
    parts: _containers.RepeatedCompositeFieldContainer[ProPartView]
    def __init__(self, edition: _Optional[_Union[Edition, str]] = ..., unlocked: _Optional[_Iterable[_Union[ProFeature, str]]] = ..., licensee: _Optional[str] = ..., expires_text: _Optional[str] = ..., source_text: _Optional[str] = ..., note: _Optional[str] = ..., install_path: _Optional[str] = ..., parts: _Optional[_Iterable[_Union[ProPartView, _Mapping]]] = ...) -> None: ...

class ProPartView(_message.Message):
    __slots__ = ("feature", "name", "title", "unlocked", "locked_text")
    FEATURE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    UNLOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    feature: ProFeature
    name: str
    title: str
    unlocked: bool
    locked_text: str
    def __init__(self, feature: _Optional[_Union[ProFeature, str]] = ..., name: _Optional[str] = ..., title: _Optional[str] = ..., unlocked: _Optional[bool] = ..., locked_text: _Optional[str] = ...) -> None: ...

class RunControl(_message.Message):
    __slots__ = ("hold", "run_for_us", "run_until_us", "step_pass", "pace_ratio", "max_speed")
    HOLD_FIELD_NUMBER: _ClassVar[int]
    RUN_FOR_US_FIELD_NUMBER: _ClassVar[int]
    RUN_UNTIL_US_FIELD_NUMBER: _ClassVar[int]
    STEP_PASS_FIELD_NUMBER: _ClassVar[int]
    PACE_RATIO_FIELD_NUMBER: _ClassVar[int]
    MAX_SPEED_FIELD_NUMBER: _ClassVar[int]
    hold: Empty
    run_for_us: int
    run_until_us: int
    step_pass: Empty
    pace_ratio: float
    max_speed: Empty
    def __init__(self, hold: _Optional[_Union[Empty, _Mapping]] = ..., run_for_us: _Optional[int] = ..., run_until_us: _Optional[int] = ..., step_pass: _Optional[_Union[Empty, _Mapping]] = ..., pace_ratio: _Optional[float] = ..., max_speed: _Optional[_Union[Empty, _Mapping]] = ...) -> None: ...

class RunReply(_message.Message):
    __slots__ = ("ack", "state")
    ACK_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    state: RunState
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., state: _Optional[_Union[RunState, _Mapping]] = ...) -> None: ...

class RunState(_message.Message):
    __slots__ = ("now_us", "mode", "pace_ratio", "behind_us", "slipped_us", "epoch", "next_event_seq", "pass_cost_us", "target_us", "queued_commands", "hold_reason", "life", "resets", "life_text", "watchdog", "reset_loop_text", "power_cut_text", "time_model", "bench_text", "peer_stop_text", "bench_chip_text", "bench_chip_hover_text", "open_breakouts", "breakout_clock_text", "breakout_clock_hover_text", "breakout_traffic_text", "breakout_traffic_hover_text", "halt", "models_problem_text", "pace_note_text", "pace_hover_text", "models_starting_text", "crash_id")
    NOW_US_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    PACE_RATIO_FIELD_NUMBER: _ClassVar[int]
    BEHIND_US_FIELD_NUMBER: _ClassVar[int]
    SLIPPED_US_FIELD_NUMBER: _ClassVar[int]
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    NEXT_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    PASS_COST_US_FIELD_NUMBER: _ClassVar[int]
    TARGET_US_FIELD_NUMBER: _ClassVar[int]
    QUEUED_COMMANDS_FIELD_NUMBER: _ClassVar[int]
    HOLD_REASON_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    RESETS_FIELD_NUMBER: _ClassVar[int]
    LIFE_TEXT_FIELD_NUMBER: _ClassVar[int]
    WATCHDOG_FIELD_NUMBER: _ClassVar[int]
    RESET_LOOP_TEXT_FIELD_NUMBER: _ClassVar[int]
    POWER_CUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    TIME_MODEL_FIELD_NUMBER: _ClassVar[int]
    BENCH_TEXT_FIELD_NUMBER: _ClassVar[int]
    PEER_STOP_TEXT_FIELD_NUMBER: _ClassVar[int]
    BENCH_CHIP_TEXT_FIELD_NUMBER: _ClassVar[int]
    BENCH_CHIP_HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    OPEN_BREAKOUTS_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_CLOCK_TEXT_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_CLOCK_HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_TRAFFIC_TEXT_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_TRAFFIC_HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    HALT_FIELD_NUMBER: _ClassVar[int]
    MODELS_PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACE_NOTE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACE_HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    MODELS_STARTING_TEXT_FIELD_NUMBER: _ClassVar[int]
    CRASH_ID_FIELD_NUMBER: _ClassVar[int]
    now_us: int
    mode: ClockMode
    pace_ratio: float
    behind_us: int
    slipped_us: int
    epoch: int
    next_event_seq: int
    pass_cost_us: int
    target_us: int
    queued_commands: int
    hold_reason: str
    life: int
    resets: int
    life_text: str
    watchdog: WatchdogState
    reset_loop_text: str
    power_cut_text: str
    time_model: TimeModelState
    bench_text: str
    peer_stop_text: str
    bench_chip_text: str
    bench_chip_hover_text: str
    open_breakouts: int
    breakout_clock_text: str
    breakout_clock_hover_text: str
    breakout_traffic_text: str
    breakout_traffic_hover_text: str
    halt: HaltView
    models_problem_text: str
    pace_note_text: str
    pace_hover_text: str
    models_starting_text: str
    crash_id: int
    def __init__(self, now_us: _Optional[int] = ..., mode: _Optional[_Union[ClockMode, str]] = ..., pace_ratio: _Optional[float] = ..., behind_us: _Optional[int] = ..., slipped_us: _Optional[int] = ..., epoch: _Optional[int] = ..., next_event_seq: _Optional[int] = ..., pass_cost_us: _Optional[int] = ..., target_us: _Optional[int] = ..., queued_commands: _Optional[int] = ..., hold_reason: _Optional[str] = ..., life: _Optional[int] = ..., resets: _Optional[int] = ..., life_text: _Optional[str] = ..., watchdog: _Optional[_Union[WatchdogState, _Mapping]] = ..., reset_loop_text: _Optional[str] = ..., power_cut_text: _Optional[str] = ..., time_model: _Optional[_Union[TimeModelState, _Mapping]] = ..., bench_text: _Optional[str] = ..., peer_stop_text: _Optional[str] = ..., bench_chip_text: _Optional[str] = ..., bench_chip_hover_text: _Optional[str] = ..., open_breakouts: _Optional[int] = ..., breakout_clock_text: _Optional[str] = ..., breakout_clock_hover_text: _Optional[str] = ..., breakout_traffic_text: _Optional[str] = ..., breakout_traffic_hover_text: _Optional[str] = ..., halt: _Optional[_Union[HaltView, _Mapping]] = ..., models_problem_text: _Optional[str] = ..., pace_note_text: _Optional[str] = ..., pace_hover_text: _Optional[str] = ..., models_starting_text: _Optional[str] = ..., crash_id: _Optional[int] = ...) -> None: ...

class WatchdogState(_message.Message):
    __slots__ = ("running", "timeout_us", "last_kick_us", "deadline_us", "remaining_us", "kicks", "is_close", "remaining_text", "last_kick_text", "text")
    RUNNING_FIELD_NUMBER: _ClassVar[int]
    TIMEOUT_US_FIELD_NUMBER: _ClassVar[int]
    LAST_KICK_US_FIELD_NUMBER: _ClassVar[int]
    DEADLINE_US_FIELD_NUMBER: _ClassVar[int]
    REMAINING_US_FIELD_NUMBER: _ClassVar[int]
    KICKS_FIELD_NUMBER: _ClassVar[int]
    IS_CLOSE_FIELD_NUMBER: _ClassVar[int]
    REMAINING_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_KICK_TEXT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    running: bool
    timeout_us: int
    last_kick_us: int
    deadline_us: int
    remaining_us: int
    kicks: int
    is_close: bool
    remaining_text: str
    last_kick_text: str
    text: str
    def __init__(self, running: _Optional[bool] = ..., timeout_us: _Optional[int] = ..., last_kick_us: _Optional[int] = ..., deadline_us: _Optional[int] = ..., remaining_us: _Optional[int] = ..., kicks: _Optional[int] = ..., is_close: _Optional[bool] = ..., remaining_text: _Optional[str] = ..., last_kick_text: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class Subscription(_message.Message):
    __slots__ = ("epoch", "from_event_seq", "filter", "with_levels")
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    FROM_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    WITH_LEVELS_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    from_event_seq: int
    filter: EventFilter
    with_levels: bool
    def __init__(self, epoch: _Optional[int] = ..., from_event_seq: _Optional[int] = ..., filter: _Optional[_Union[EventFilter, _Mapping]] = ..., with_levels: _Optional[bool] = ...) -> None: ...

class ReadEventsRequest(_message.Message):
    __slots__ = ("epoch", "from_event_seq", "max_events", "filter", "with_levels", "from_us", "to_us")
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    FROM_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    MAX_EVENTS_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    WITH_LEVELS_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    from_event_seq: int
    max_events: int
    filter: EventFilter
    with_levels: bool
    from_us: int
    to_us: int
    def __init__(self, epoch: _Optional[int] = ..., from_event_seq: _Optional[int] = ..., max_events: _Optional[int] = ..., filter: _Optional[_Union[EventFilter, _Mapping]] = ..., with_levels: _Optional[bool] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ...) -> None: ...

class EventFilter(_message.Message):
    __slots__ = ("kinds", "channel_ids", "bus_ids", "sample_stride", "pin_ids", "call_functions", "interrupt_ids", "dma_ids", "chain_ids", "pwm_ids", "call_lines", "rtt_channels", "bus_addresses", "payload_limit")
    KINDS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    BUS_IDS_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_STRIDE_FIELD_NUMBER: _ClassVar[int]
    PIN_IDS_FIELD_NUMBER: _ClassVar[int]
    CALL_FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_IDS_FIELD_NUMBER: _ClassVar[int]
    DMA_IDS_FIELD_NUMBER: _ClassVar[int]
    CHAIN_IDS_FIELD_NUMBER: _ClassVar[int]
    PWM_IDS_FIELD_NUMBER: _ClassVar[int]
    CALL_LINES_FIELD_NUMBER: _ClassVar[int]
    RTT_CHANNELS_FIELD_NUMBER: _ClassVar[int]
    BUS_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_LIMIT_FIELD_NUMBER: _ClassVar[int]
    kinds: _containers.RepeatedScalarFieldContainer[EventKind]
    channel_ids: _containers.RepeatedScalarFieldContainer[int]
    bus_ids: _containers.RepeatedScalarFieldContainer[int]
    sample_stride: int
    pin_ids: _containers.RepeatedScalarFieldContainer[int]
    call_functions: _containers.RepeatedScalarFieldContainer[str]
    interrupt_ids: _containers.RepeatedScalarFieldContainer[int]
    dma_ids: _containers.RepeatedScalarFieldContainer[int]
    chain_ids: _containers.RepeatedScalarFieldContainer[int]
    pwm_ids: _containers.RepeatedScalarFieldContainer[int]
    call_lines: _containers.RepeatedCompositeFieldContainer[CodeLine]
    rtt_channels: _containers.RepeatedScalarFieldContainer[int]
    bus_addresses: _containers.RepeatedScalarFieldContainer[int]
    payload_limit: int
    def __init__(self, kinds: _Optional[_Iterable[_Union[EventKind, str]]] = ..., channel_ids: _Optional[_Iterable[int]] = ..., bus_ids: _Optional[_Iterable[int]] = ..., sample_stride: _Optional[int] = ..., pin_ids: _Optional[_Iterable[int]] = ..., call_functions: _Optional[_Iterable[str]] = ..., interrupt_ids: _Optional[_Iterable[int]] = ..., dma_ids: _Optional[_Iterable[int]] = ..., chain_ids: _Optional[_Iterable[int]] = ..., pwm_ids: _Optional[_Iterable[int]] = ..., call_lines: _Optional[_Iterable[_Union[CodeLine, _Mapping]]] = ..., rtt_channels: _Optional[_Iterable[int]] = ..., bus_addresses: _Optional[_Iterable[int]] = ..., payload_limit: _Optional[int] = ...) -> None: ...

class EventBatch(_message.Message):
    __slots__ = ("epoch", "events", "lost", "next_event_seq", "sim_now_us", "epoch_changed", "levels")
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    LOST_FIELD_NUMBER: _ClassVar[int]
    NEXT_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    SIM_NOW_US_FIELD_NUMBER: _ClassVar[int]
    EPOCH_CHANGED_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    events: _containers.RepeatedCompositeFieldContainer[Event]
    lost: _containers.RepeatedCompositeFieldContainer[Lost]
    next_event_seq: int
    sim_now_us: int
    epoch_changed: bool
    levels: LevelsBefore
    def __init__(self, epoch: _Optional[int] = ..., events: _Optional[_Iterable[_Union[Event, _Mapping]]] = ..., lost: _Optional[_Iterable[_Union[Lost, _Mapping]]] = ..., next_event_seq: _Optional[int] = ..., sim_now_us: _Optional[int] = ..., epoch_changed: _Optional[bool] = ..., levels: _Optional[_Union[LevelsBefore, _Mapping]] = ...) -> None: ...

class LevelsBefore(_message.Message):
    __slots__ = ("before_event_seq", "pins", "channels")
    BEFORE_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    before_event_seq: int
    pins: _containers.RepeatedCompositeFieldContainer[PinLevelSince]
    channels: _containers.RepeatedCompositeFieldContainer[ChannelValueSince]
    def __init__(self, before_event_seq: _Optional[int] = ..., pins: _Optional[_Iterable[_Union[PinLevelSince, _Mapping]]] = ..., channels: _Optional[_Iterable[_Union[ChannelValueSince, _Mapping]]] = ...) -> None: ...

class PinLevelSince(_message.Message):
    __slots__ = ("pin_id", "high", "since_us")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    high: bool
    since_us: int
    def __init__(self, pin_id: _Optional[int] = ..., high: _Optional[bool] = ..., since_us: _Optional[int] = ...) -> None: ...

class ChannelValueSince(_message.Message):
    __slots__ = ("channel_id", "value", "since_us")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    value: float
    since_us: int
    def __init__(self, channel_id: _Optional[int] = ..., value: _Optional[float] = ..., since_us: _Optional[int] = ...) -> None: ...

class Event(_message.Message):
    __slots__ = ("event_seq", "sim_us", "sample", "pin", "exchange", "call", "command", "job", "fault", "run", "trigger_fired", "trigger_disarmed", "reset", "life", "flash", "interrupt", "dma", "chain", "task", "pwm", "graph_switch", "breakout", "rtt", "switching")
    EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_FIELD_NUMBER: _ClassVar[int]
    CALL_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    JOB_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    RUN_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIRED_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_DISARMED_FIELD_NUMBER: _ClassVar[int]
    RESET_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    FLASH_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_FIELD_NUMBER: _ClassVar[int]
    DMA_FIELD_NUMBER: _ClassVar[int]
    CHAIN_FIELD_NUMBER: _ClassVar[int]
    TASK_FIELD_NUMBER: _ClassVar[int]
    PWM_FIELD_NUMBER: _ClassVar[int]
    GRAPH_SWITCH_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_FIELD_NUMBER: _ClassVar[int]
    RTT_FIELD_NUMBER: _ClassVar[int]
    SWITCHING_FIELD_NUMBER: _ClassVar[int]
    event_seq: int
    sim_us: int
    sample: Sample
    pin: PinChange
    exchange: Exchange
    call: Call
    command: CommandApplied
    job: JobEvent
    fault: Fault
    run: RunEvent
    trigger_fired: TriggerFired
    trigger_disarmed: TriggerDisarmed
    reset: ResetMark
    life: LifeMark
    flash: FlashMark
    interrupt: InterruptEvent
    dma: DmaEvent
    chain: ChainFire
    task: TaskSwitch
    pwm: PwmChange
    graph_switch: GraphSwitchEvent
    breakout: BreakoutEvent
    rtt: RttEvent
    switching: SwitchingEvent
    def __init__(self, event_seq: _Optional[int] = ..., sim_us: _Optional[int] = ..., sample: _Optional[_Union[Sample, _Mapping]] = ..., pin: _Optional[_Union[PinChange, _Mapping]] = ..., exchange: _Optional[_Union[Exchange, _Mapping]] = ..., call: _Optional[_Union[Call, _Mapping]] = ..., command: _Optional[_Union[CommandApplied, _Mapping]] = ..., job: _Optional[_Union[JobEvent, _Mapping]] = ..., fault: _Optional[_Union[Fault, _Mapping]] = ..., run: _Optional[_Union[RunEvent, _Mapping]] = ..., trigger_fired: _Optional[_Union[TriggerFired, _Mapping]] = ..., trigger_disarmed: _Optional[_Union[TriggerDisarmed, _Mapping]] = ..., reset: _Optional[_Union[ResetMark, _Mapping]] = ..., life: _Optional[_Union[LifeMark, _Mapping]] = ..., flash: _Optional[_Union[FlashMark, _Mapping]] = ..., interrupt: _Optional[_Union[InterruptEvent, _Mapping]] = ..., dma: _Optional[_Union[DmaEvent, _Mapping]] = ..., chain: _Optional[_Union[ChainFire, _Mapping]] = ..., task: _Optional[_Union[TaskSwitch, _Mapping]] = ..., pwm: _Optional[_Union[PwmChange, _Mapping]] = ..., graph_switch: _Optional[_Union[GraphSwitchEvent, _Mapping]] = ..., breakout: _Optional[_Union[BreakoutEvent, _Mapping]] = ..., rtt: _Optional[_Union[RttEvent, _Mapping]] = ..., switching: _Optional[_Union[SwitchingEvent, _Mapping]] = ...) -> None: ...

class ResetMark(_message.Message):
    __slots__ = ("cause", "cause_text", "life", "reason", "jump_target", "text")
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    CAUSE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    JUMP_TARGET_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    cause: ResetCause
    cause_text: str
    life: int
    reason: LifeEndReason
    jump_target: int
    text: str
    def __init__(self, cause: _Optional[_Union[ResetCause, str]] = ..., cause_text: _Optional[str] = ..., life: _Optional[int] = ..., reason: _Optional[_Union[LifeEndReason, str]] = ..., jump_target: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class LifeMark(_message.Message):
    __slots__ = ("life", "image", "partition", "entered_by", "text")
    LIFE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    ENTERED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    life: int
    image: str
    partition: str
    entered_by: EnteredBy
    text: str
    def __init__(self, life: _Optional[int] = ..., image: _Optional[str] = ..., partition: _Optional[str] = ..., entered_by: _Optional[_Union[EnteredBy, str]] = ..., text: _Optional[str] = ...) -> None: ...

class FlashMark(_message.Message):
    __slots__ = ("kind", "offset", "length", "partition", "source")
    KIND_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    kind: FlashMarkKind
    offset: int
    length: int
    partition: str
    source: ChangeSource
    def __init__(self, kind: _Optional[_Union[FlashMarkKind, str]] = ..., offset: _Optional[int] = ..., length: _Optional[int] = ..., partition: _Optional[str] = ..., source: _Optional[_Union[ChangeSource, str]] = ...) -> None: ...

class InterruptEvent(_message.Message):
    __slots__ = ("source_id", "kind", "latency_us", "duration_us", "host_ns", "lost", "cause", "point", "line", "by_race", "place")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LATENCY_US_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    HOST_NS_FIELD_NUMBER: _ClassVar[int]
    LOST_FIELD_NUMBER: _ClassVar[int]
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    POINT_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    BY_RACE_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    source_id: int
    kind: InterruptEventKind
    latency_us: int
    duration_us: int
    host_ns: int
    lost: int
    cause: Source
    point: int
    line: int
    by_race: bool
    place: CodePlace
    def __init__(self, source_id: _Optional[int] = ..., kind: _Optional[_Union[InterruptEventKind, str]] = ..., latency_us: _Optional[int] = ..., duration_us: _Optional[int] = ..., host_ns: _Optional[int] = ..., lost: _Optional[int] = ..., cause: _Optional[_Union[Source, str]] = ..., point: _Optional[int] = ..., line: _Optional[int] = ..., by_race: _Optional[bool] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ...) -> None: ...

class DmaEvent(_message.Message):
    __slots__ = ("dma_id", "kind", "address", "length", "width", "position", "lap", "access", "write", "pc", "access_address", "count", "on_stack", "reason", "place", "text")
    DMA_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    LAP_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    WRITE_FIELD_NUMBER: _ClassVar[int]
    PC_FIELD_NUMBER: _ClassVar[int]
    ACCESS_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    ON_STACK_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    dma_id: int
    kind: DmaEventKind
    address: int
    length: int
    width: int
    position: int
    lap: int
    access: DmaAccess
    write: bool
    pc: int
    access_address: int
    count: int
    on_stack: bool
    reason: DmaGuardOff
    place: CodePlace
    text: str
    def __init__(self, dma_id: _Optional[int] = ..., kind: _Optional[_Union[DmaEventKind, str]] = ..., address: _Optional[int] = ..., length: _Optional[int] = ..., width: _Optional[int] = ..., position: _Optional[int] = ..., lap: _Optional[int] = ..., access: _Optional[_Union[DmaAccess, str]] = ..., write: _Optional[bool] = ..., pc: _Optional[int] = ..., access_address: _Optional[int] = ..., count: _Optional[int] = ..., on_stack: _Optional[bool] = ..., reason: _Optional[_Union[DmaGuardOff, str]] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ..., text: _Optional[str] = ...) -> None: ...

class Lost(_message.Message):
    __slots__ = ("from_event_seq", "to_event_seq", "from_us", "to_us", "reason", "rings")
    FROM_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    TO_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    RINGS_FIELD_NUMBER: _ClassVar[int]
    from_event_seq: int
    to_event_seq: int
    from_us: int
    to_us: int
    reason: LossReason
    rings: _containers.RepeatedCompositeFieldContainer[RingLossView]
    def __init__(self, from_event_seq: _Optional[int] = ..., to_event_seq: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., reason: _Optional[_Union[LossReason, str]] = ..., rings: _Optional[_Iterable[_Union[RingLossView, _Mapping]]] = ...) -> None: ...

class RingLossView(_message.Message):
    __slots__ = ("ring", "dropped", "text")
    RING_FIELD_NUMBER: _ClassVar[int]
    DROPPED_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ring: str
    dropped: int
    text: str
    def __init__(self, ring: _Optional[str] = ..., dropped: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class Sample(_message.Message):
    __slots__ = ("channel_id", "value")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    value: float
    def __init__(self, channel_id: _Optional[int] = ..., value: _Optional[float] = ...) -> None: ...

class PinChange(_message.Message):
    __slots__ = ("pin_id", "high", "source", "command_seq", "source_id", "call_site", "sender_device", "late_us")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    COMMAND_SEQ_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_SITE_FIELD_NUMBER: _ClassVar[int]
    SENDER_DEVICE_FIELD_NUMBER: _ClassVar[int]
    LATE_US_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    high: bool
    source: Source
    command_seq: int
    source_id: int
    call_site: int
    sender_device: str
    late_us: int
    def __init__(self, pin_id: _Optional[int] = ..., high: _Optional[bool] = ..., source: _Optional[_Union[Source, str]] = ..., command_seq: _Optional[int] = ..., source_id: _Optional[int] = ..., call_site: _Optional[int] = ..., sender_device: _Optional[str] = ..., late_us: _Optional[int] = ...) -> None: ...

class Call(_message.Message):
    __slots__ = ("function", "peripheral", "call_site")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    PERIPHERAL_FIELD_NUMBER: _ClassVar[int]
    CALL_SITE_FIELD_NUMBER: _ClassVar[int]
    function: str
    peripheral: str
    call_site: int
    def __init__(self, function: _Optional[str] = ..., peripheral: _Optional[str] = ..., call_site: _Optional[int] = ...) -> None: ...

class Exchange(_message.Message):
    __slots__ = ("bus_id", "start_us", "end_us", "direction", "address_value", "payload", "response", "payload_length", "response_length", "accepted", "refusal", "source", "source_name", "source_id", "requested_at_us", "command_seq", "can", "uart", "i2c", "spi", "ethernet", "sender_text", "sender_device", "acknowledged_by_text", "refused_text", "host_text", "call_site", "late_us", "late_text", "register_accesses", "register_access_count")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    START_US_FIELD_NUMBER: _ClassVar[int]
    END_US_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_VALUE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_LENGTH_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_LENGTH_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_AT_US_FIELD_NUMBER: _ClassVar[int]
    COMMAND_SEQ_FIELD_NUMBER: _ClassVar[int]
    CAN_FIELD_NUMBER: _ClassVar[int]
    UART_FIELD_NUMBER: _ClassVar[int]
    I2C_FIELD_NUMBER: _ClassVar[int]
    SPI_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_FIELD_NUMBER: _ClassVar[int]
    SENDER_TEXT_FIELD_NUMBER: _ClassVar[int]
    SENDER_DEVICE_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGED_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFUSED_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_TEXT_FIELD_NUMBER: _ClassVar[int]
    CALL_SITE_FIELD_NUMBER: _ClassVar[int]
    LATE_US_FIELD_NUMBER: _ClassVar[int]
    LATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REGISTER_ACCESSES_FIELD_NUMBER: _ClassVar[int]
    REGISTER_ACCESS_COUNT_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    start_us: int
    end_us: int
    direction: Direction
    address_value: int
    payload: bytes
    response: bytes
    payload_length: int
    response_length: int
    accepted: bool
    refusal: Refusal
    source: Source
    source_name: str
    source_id: int
    requested_at_us: int
    command_seq: int
    can: CanDetail
    uart: UartDetail
    i2c: I2cDetail
    spi: SpiDetail
    ethernet: EthernetDetail
    sender_text: str
    sender_device: str
    acknowledged_by_text: str
    refused_text: str
    host_text: str
    call_site: int
    late_us: int
    late_text: str
    register_accesses: _containers.RepeatedCompositeFieldContainer[RegisterAccess]
    register_access_count: int
    def __init__(self, bus_id: _Optional[int] = ..., start_us: _Optional[int] = ..., end_us: _Optional[int] = ..., direction: _Optional[_Union[Direction, str]] = ..., address_value: _Optional[int] = ..., payload: _Optional[bytes] = ..., response: _Optional[bytes] = ..., payload_length: _Optional[int] = ..., response_length: _Optional[int] = ..., accepted: _Optional[bool] = ..., refusal: _Optional[_Union[Refusal, str]] = ..., source: _Optional[_Union[Source, str]] = ..., source_name: _Optional[str] = ..., source_id: _Optional[int] = ..., requested_at_us: _Optional[int] = ..., command_seq: _Optional[int] = ..., can: _Optional[_Union[CanDetail, _Mapping]] = ..., uart: _Optional[_Union[UartDetail, _Mapping]] = ..., i2c: _Optional[_Union[I2cDetail, _Mapping]] = ..., spi: _Optional[_Union[SpiDetail, _Mapping]] = ..., ethernet: _Optional[_Union[EthernetDetail, _Mapping]] = ..., sender_text: _Optional[str] = ..., sender_device: _Optional[str] = ..., acknowledged_by_text: _Optional[str] = ..., refused_text: _Optional[str] = ..., host_text: _Optional[str] = ..., call_site: _Optional[int] = ..., late_us: _Optional[int] = ..., late_text: _Optional[str] = ..., register_accesses: _Optional[_Iterable[_Union[RegisterAccess, _Mapping]]] = ..., register_access_count: _Optional[int] = ...) -> None: ...

class EthernetDetail(_message.Message):
    __slots__ = ("destination", "source", "ethertype", "vlan", "loss", "data_offset", "destination_text")
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    ETHERTYPE_FIELD_NUMBER: _ClassVar[int]
    VLAN_FIELD_NUMBER: _ClassVar[int]
    LOSS_FIELD_NUMBER: _ClassVar[int]
    DATA_OFFSET_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_TEXT_FIELD_NUMBER: _ClassVar[int]
    destination: bytes
    source: bytes
    ethertype: int
    vlan: int
    loss: EthernetLoss
    data_offset: int
    destination_text: str
    def __init__(self, destination: _Optional[bytes] = ..., source: _Optional[bytes] = ..., ethertype: _Optional[int] = ..., vlan: _Optional[int] = ..., loss: _Optional[_Union[EthernetLoss, str]] = ..., data_offset: _Optional[int] = ..., destination_text: _Optional[str] = ...) -> None: ...

class CanDetail(_message.Message):
    __slots__ = ("extended", "remote", "dlc", "fd", "brs", "esi", "error_frame")
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    REMOTE_FIELD_NUMBER: _ClassVar[int]
    DLC_FIELD_NUMBER: _ClassVar[int]
    FD_FIELD_NUMBER: _ClassVar[int]
    BRS_FIELD_NUMBER: _ClassVar[int]
    ESI_FIELD_NUMBER: _ClassVar[int]
    ERROR_FRAME_FIELD_NUMBER: _ClassVar[int]
    extended: bool
    remote: bool
    dlc: int
    fd: bool
    brs: bool
    esi: bool
    error_frame: bool
    def __init__(self, extended: _Optional[bool] = ..., remote: _Optional[bool] = ..., dlc: _Optional[int] = ..., fd: _Optional[bool] = ..., brs: _Optional[bool] = ..., esi: _Optional[bool] = ..., error_frame: _Optional[bool] = ...) -> None: ...

class UartDetail(_message.Message):
    __slots__ = ("error_kind",)
    ERROR_KIND_FIELD_NUMBER: _ClassVar[int]
    error_kind: str
    def __init__(self, error_kind: _Optional[str] = ...) -> None: ...

class I2cDetail(_message.Message):
    __slots__ = ("is_read", "acknowledged", "register", "repeated_start")
    IS_READ_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGED_FIELD_NUMBER: _ClassVar[int]
    REGISTER_FIELD_NUMBER: _ClassVar[int]
    REPEATED_START_FIELD_NUMBER: _ClassVar[int]
    is_read: bool
    acknowledged: bool
    register: int
    repeated_start: bool
    def __init__(self, is_read: _Optional[bool] = ..., acknowledged: _Optional[bool] = ..., register: _Optional[int] = ..., repeated_start: _Optional[bool] = ...) -> None: ...

class SpiDetail(_message.Message):
    __slots__ = ("chip_select",)
    CHIP_SELECT_FIELD_NUMBER: _ClassVar[int]
    chip_select: int
    def __init__(self, chip_select: _Optional[int] = ...) -> None: ...

class CommandApplied(_message.Message):
    __slots__ = ("command_seq", "description", "encoded", "truncated")
    COMMAND_SEQ_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ENCODED_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    command_seq: int
    description: str
    encoded: bytes
    truncated: bool
    def __init__(self, command_seq: _Optional[int] = ..., description: _Optional[str] = ..., encoded: _Optional[bytes] = ..., truncated: _Optional[bool] = ...) -> None: ...

class JobEvent(_message.Message):
    __slots__ = ("job_id", "kind", "text")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STARTED: _ClassVar[JobEvent.Kind]
        STOPPED: _ClassVar[JobEvent.Kind]
        FINISHED: _ClassVar[JobEvent.Kind]
        REFUSED: _ClassVar[JobEvent.Kind]
        LATE: _ClassVar[JobEvent.Kind]
    STARTED: JobEvent.Kind
    STOPPED: JobEvent.Kind
    FINISHED: JobEvent.Kind
    REFUSED: JobEvent.Kind
    LATE: JobEvent.Kind
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    job_id: int
    kind: JobEvent.Kind
    text: str
    def __init__(self, job_id: _Optional[int] = ..., kind: _Optional[_Union[JobEvent.Kind, str]] = ..., text: _Optional[str] = ...) -> None: ...

class Fault(_message.Message):
    __slots__ = ("source", "text")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    source: str
    text: str
    def __init__(self, source: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class RunEvent(_message.Message):
    __slots__ = ("kind", "amount_us", "mode")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        REACHED: _ClassVar[RunEvent.Kind]
        HELD: _ClassVar[RunEvent.Kind]
        SLIPPED: _ClassVar[RunEvent.Kind]
        MODE_CHANGED: _ClassVar[RunEvent.Kind]
    REACHED: RunEvent.Kind
    HELD: RunEvent.Kind
    SLIPPED: RunEvent.Kind
    MODE_CHANGED: RunEvent.Kind
    KIND_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_US_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    kind: RunEvent.Kind
    amount_us: int
    mode: ClockMode
    def __init__(self, kind: _Optional[_Union[RunEvent.Kind, str]] = ..., amount_us: _Optional[int] = ..., mode: _Optional[_Union[ClockMode, str]] = ...) -> None: ...

class ClearRequest(_message.Message):
    __slots__ = ("epoch",)
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    def __init__(self, epoch: _Optional[int] = ...) -> None: ...

class PinDrive(_message.Message):
    __slots__ = ("pin_id", "high", "toggle", "active", "when")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    TOGGLE_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    high: bool
    toggle: Empty
    active: bool
    when: When
    def __init__(self, pin_id: _Optional[int] = ..., high: _Optional[bool] = ..., toggle: _Optional[_Union[Empty, _Mapping]] = ..., active: _Optional[bool] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class PinDriven(_message.Message):
    __slots__ = ("ack", "high", "active", "overridden_text")
    ACK_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    OVERRIDDEN_TEXT_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    high: bool
    active: bool
    overridden_text: str
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., high: _Optional[bool] = ..., active: _Optional[bool] = ..., overridden_text: _Optional[str] = ...) -> None: ...

class WatchStarted(_message.Message):
    __slots__ = ("watch", "ack")
    WATCH_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    watch: WatchView
    ack: Ack
    def __init__(self, watch: _Optional[_Union[WatchView, _Mapping]] = ..., ack: _Optional[_Union[Ack, _Mapping]] = ...) -> None: ...

class BusMessage(_message.Message):
    __slots__ = ("bus_id", "address", "payload", "extended", "dlc", "remote", "fd", "brs", "chunk_bytes", "byte_gap_us", "ethernet_frame")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    DLC_FIELD_NUMBER: _ClassVar[int]
    REMOTE_FIELD_NUMBER: _ClassVar[int]
    FD_FIELD_NUMBER: _ClassVar[int]
    BRS_FIELD_NUMBER: _ClassVar[int]
    CHUNK_BYTES_FIELD_NUMBER: _ClassVar[int]
    BYTE_GAP_US_FIELD_NUMBER: _ClassVar[int]
    ETHERNET_FRAME_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    address: int
    payload: bytes
    extended: bool
    dlc: int
    remote: bool
    fd: bool
    brs: bool
    chunk_bytes: int
    byte_gap_us: int
    ethernet_frame: bytes
    def __init__(self, bus_id: _Optional[int] = ..., address: _Optional[int] = ..., payload: _Optional[bytes] = ..., extended: _Optional[bool] = ..., dlc: _Optional[int] = ..., remote: _Optional[bool] = ..., fd: _Optional[bool] = ..., brs: _Optional[bool] = ..., chunk_bytes: _Optional[int] = ..., byte_gap_us: _Optional[int] = ..., ethernet_frame: _Optional[bytes] = ...) -> None: ...

class BusMessageRequest(_message.Message):
    __slots__ = ("message", "when")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    message: BusMessage
    when: When
    def __init__(self, message: _Optional[_Union[BusMessage, _Mapping]] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class BusMessageReply(_message.Message):
    __slots__ = ("ack", "summary")
    ACK_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    summary: str
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., summary: _Optional[str] = ...) -> None: ...

class SendJob(_message.Message):
    __slots__ = ("name", "steps", "repeat", "start", "random_seed")
    NAME_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    REPEAT_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    RANDOM_SEED_FIELD_NUMBER: _ClassVar[int]
    name: str
    steps: _containers.RepeatedCompositeFieldContainer[SendStep]
    repeat: Repeat
    start: When
    random_seed: int
    def __init__(self, name: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[SendStep, _Mapping]]] = ..., repeat: _Optional[_Union[Repeat, _Mapping]] = ..., start: _Optional[_Union[When, _Mapping]] = ..., random_seed: _Optional[int] = ...) -> None: ...

class SendStep(_message.Message):
    __slots__ = ("after_us", "message", "counters", "checksums", "random_bytes")
    AFTER_US_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    COUNTERS_FIELD_NUMBER: _ClassVar[int]
    CHECKSUMS_FIELD_NUMBER: _ClassVar[int]
    RANDOM_BYTES_FIELD_NUMBER: _ClassVar[int]
    after_us: int
    message: BusMessage
    counters: _containers.RepeatedCompositeFieldContainer[CounterField]
    checksums: _containers.RepeatedCompositeFieldContainer[ChecksumField]
    random_bytes: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, after_us: _Optional[int] = ..., message: _Optional[_Union[BusMessage, _Mapping]] = ..., counters: _Optional[_Iterable[_Union[CounterField, _Mapping]]] = ..., checksums: _Optional[_Iterable[_Union[ChecksumField, _Mapping]]] = ..., random_bytes: _Optional[_Iterable[int]] = ...) -> None: ...

class Repeat(_message.Message):
    __slots__ = ("times", "until_stopped", "period_us", "burst")
    TIMES_FIELD_NUMBER: _ClassVar[int]
    UNTIL_STOPPED_FIELD_NUMBER: _ClassVar[int]
    PERIOD_US_FIELD_NUMBER: _ClassVar[int]
    BURST_FIELD_NUMBER: _ClassVar[int]
    times: int
    until_stopped: bool
    period_us: int
    burst: int
    def __init__(self, times: _Optional[int] = ..., until_stopped: _Optional[bool] = ..., period_us: _Optional[int] = ..., burst: _Optional[int] = ...) -> None: ...

class CounterField(_message.Message):
    __slots__ = ("byte_offset", "width_bytes", "big_endian", "start", "step", "wrap")
    BYTE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    WIDTH_BYTES_FIELD_NUMBER: _ClassVar[int]
    BIG_ENDIAN_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    STEP_FIELD_NUMBER: _ClassVar[int]
    WRAP_FIELD_NUMBER: _ClassVar[int]
    byte_offset: int
    width_bytes: int
    big_endian: bool
    start: int
    step: int
    wrap: bool
    def __init__(self, byte_offset: _Optional[int] = ..., width_bytes: _Optional[int] = ..., big_endian: _Optional[bool] = ..., start: _Optional[int] = ..., step: _Optional[int] = ..., wrap: _Optional[bool] = ...) -> None: ...

class ChecksumField(_message.Message):
    __slots__ = ("byte_offset", "kind", "from_byte", "to_byte", "polynomial")
    BYTE_OFFSET_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FROM_BYTE_FIELD_NUMBER: _ClassVar[int]
    TO_BYTE_FIELD_NUMBER: _ClassVar[int]
    POLYNOMIAL_FIELD_NUMBER: _ClassVar[int]
    byte_offset: int
    kind: str
    from_byte: int
    to_byte: int
    polynomial: int
    def __init__(self, byte_offset: _Optional[int] = ..., kind: _Optional[str] = ..., from_byte: _Optional[int] = ..., to_byte: _Optional[int] = ..., polynomial: _Optional[int] = ...) -> None: ...

class JobChoice(_message.Message):
    __slots__ = ("job_id",)
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    job_id: int
    def __init__(self, job_id: _Optional[int] = ...) -> None: ...

class JobView(_message.Message):
    __slots__ = ("job_id", "name", "state", "next_due_us", "sent", "late", "last_error", "ack", "started_at_us")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        WAITING: _ClassVar[JobView.State]
        RUNNING: _ClassVar[JobView.State]
        FINISHED: _ClassVar[JobView.State]
        STOPPED: _ClassVar[JobView.State]
        REFUSED: _ClassVar[JobView.State]
    WAITING: JobView.State
    RUNNING: JobView.State
    FINISHED: JobView.State
    STOPPED: JobView.State
    REFUSED: JobView.State
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    NEXT_DUE_US_FIELD_NUMBER: _ClassVar[int]
    SENT_FIELD_NUMBER: _ClassVar[int]
    LATE_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_US_FIELD_NUMBER: _ClassVar[int]
    job_id: int
    name: str
    state: JobView.State
    next_due_us: int
    sent: int
    late: int
    last_error: str
    ack: Ack
    started_at_us: int
    def __init__(self, job_id: _Optional[int] = ..., name: _Optional[str] = ..., state: _Optional[_Union[JobView.State, str]] = ..., next_due_us: _Optional[int] = ..., sent: _Optional[int] = ..., late: _Optional[int] = ..., last_error: _Optional[str] = ..., ack: _Optional[_Union[Ack, _Mapping]] = ..., started_at_us: _Optional[int] = ...) -> None: ...

class JobList(_message.Message):
    __slots__ = ("jobs",)
    JOBS_FIELD_NUMBER: _ClassVar[int]
    jobs: _containers.RepeatedCompositeFieldContainer[JobView]
    def __init__(self, jobs: _Optional[_Iterable[_Union[JobView, _Mapping]]] = ...) -> None: ...

class TriggerSpec(_message.Message):
    __slots__ = ("label", "condition", "mode", "pre_us", "post_us", "capture_us", "armed_by", "replaces_trigger_id", "when")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    PRE_US_FIELD_NUMBER: _ClassVar[int]
    POST_US_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_US_FIELD_NUMBER: _ClassVar[int]
    ARMED_BY_FIELD_NUMBER: _ClassVar[int]
    REPLACES_TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    label: str
    condition: TriggerCondition
    mode: TriggerMode
    pre_us: int
    post_us: int
    capture_us: int
    armed_by: str
    replaces_trigger_id: int
    when: When
    def __init__(self, label: _Optional[str] = ..., condition: _Optional[_Union[TriggerCondition, _Mapping]] = ..., mode: _Optional[_Union[TriggerMode, str]] = ..., pre_us: _Optional[int] = ..., post_us: _Optional[int] = ..., capture_us: _Optional[int] = ..., armed_by: _Optional[str] = ..., replaces_trigger_id: _Optional[int] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class TriggerCondition(_message.Message):
    __slots__ = ("edge", "pattern", "edge_while", "width", "quiet", "value", "analog", "exchange", "sequence", "bus_received", "bus_timeout", "clock", "start", "interrupt", "reset", "pwm", "pwm_legs")
    EDGE_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    EDGE_WHILE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    QUIET_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ANALOG_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    BUS_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    BUS_TIMEOUT_FIELD_NUMBER: _ClassVar[int]
    CLOCK_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_FIELD_NUMBER: _ClassVar[int]
    RESET_FIELD_NUMBER: _ClassVar[int]
    PWM_FIELD_NUMBER: _ClassVar[int]
    PWM_LEGS_FIELD_NUMBER: _ClassVar[int]
    edge: EdgeCondition
    pattern: PatternCondition
    edge_while: EdgeWhileCondition
    width: WidthCondition
    quiet: QuietCondition
    value: ValueCondition
    analog: AnalogCondition
    exchange: ExchangeCondition
    sequence: SequenceCondition
    bus_received: BusReceivedCondition
    bus_timeout: BusTimeoutCondition
    clock: ClockCondition
    start: StartCondition
    interrupt: InterruptCondition
    reset: ResetCondition
    pwm: PwmCondition
    pwm_legs: PwmLegsCondition
    def __init__(self, edge: _Optional[_Union[EdgeCondition, _Mapping]] = ..., pattern: _Optional[_Union[PatternCondition, _Mapping]] = ..., edge_while: _Optional[_Union[EdgeWhileCondition, _Mapping]] = ..., width: _Optional[_Union[WidthCondition, _Mapping]] = ..., quiet: _Optional[_Union[QuietCondition, _Mapping]] = ..., value: _Optional[_Union[ValueCondition, _Mapping]] = ..., analog: _Optional[_Union[AnalogCondition, _Mapping]] = ..., exchange: _Optional[_Union[ExchangeCondition, _Mapping]] = ..., sequence: _Optional[_Union[SequenceCondition, _Mapping]] = ..., bus_received: _Optional[_Union[BusReceivedCondition, _Mapping]] = ..., bus_timeout: _Optional[_Union[BusTimeoutCondition, _Mapping]] = ..., clock: _Optional[_Union[ClockCondition, _Mapping]] = ..., start: _Optional[_Union[StartCondition, _Mapping]] = ..., interrupt: _Optional[_Union[InterruptCondition, _Mapping]] = ..., reset: _Optional[_Union[ResetCondition, _Mapping]] = ..., pwm: _Optional[_Union[PwmCondition, _Mapping]] = ..., pwm_legs: _Optional[_Union[PwmLegsCondition, _Mapping]] = ...) -> None: ...

class EdgeCondition(_message.Message):
    __slots__ = ("pin_id", "polarity")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    POLARITY_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    polarity: EdgePolarity
    def __init__(self, pin_id: _Optional[int] = ..., polarity: _Optional[_Union[EdgePolarity, str]] = ...) -> None: ...

class PinLevelCondition(_message.Message):
    __slots__ = ("pin_id", "high")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    high: bool
    def __init__(self, pin_id: _Optional[int] = ..., high: _Optional[bool] = ...) -> None: ...

class PatternCondition(_message.Message):
    __slots__ = ("levels",)
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    levels: _containers.RepeatedCompositeFieldContainer[PinLevelCondition]
    def __init__(self, levels: _Optional[_Iterable[_Union[PinLevelCondition, _Mapping]]] = ...) -> None: ...

class EdgeWhileCondition(_message.Message):
    __slots__ = ("edge", "levels")
    EDGE_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    edge: EdgeCondition
    levels: _containers.RepeatedCompositeFieldContainer[PinLevelCondition]
    def __init__(self, edge: _Optional[_Union[EdgeCondition, _Mapping]] = ..., levels: _Optional[_Iterable[_Union[PinLevelCondition, _Mapping]]] = ...) -> None: ...

class WidthCondition(_message.Message):
    __slots__ = ("pin_id", "high", "op", "duration_us")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    high: bool
    op: Comparison
    duration_us: int
    def __init__(self, pin_id: _Optional[int] = ..., high: _Optional[bool] = ..., op: _Optional[_Union[Comparison, str]] = ..., duration_us: _Optional[int] = ...) -> None: ...

class QuietCondition(_message.Message):
    __slots__ = ("pin_id", "duration_us")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    duration_us: int
    def __init__(self, pin_id: _Optional[int] = ..., duration_us: _Optional[int] = ...) -> None: ...

class ValueCondition(_message.Message):
    __slots__ = ("channel_id", "op", "value", "mask", "on_change")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    MASK_FIELD_NUMBER: _ClassVar[int]
    ON_CHANGE_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    op: Comparison
    value: int
    mask: int
    on_change: bool
    def __init__(self, channel_id: _Optional[int] = ..., op: _Optional[_Union[Comparison, str]] = ..., value: _Optional[int] = ..., mask: _Optional[int] = ..., on_change: _Optional[bool] = ...) -> None: ...

class AnalogCondition(_message.Message):
    __slots__ = ("channel_id", "level", "hysteresis", "direction")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    HYSTERESIS_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    level: float
    hysteresis: float
    direction: EdgePolarity
    def __init__(self, channel_id: _Optional[int] = ..., level: _Optional[float] = ..., hysteresis: _Optional[float] = ..., direction: _Optional[_Union[EdgePolarity, str]] = ...) -> None: ...

class ExchangeCondition(_message.Message):
    __slots__ = ("bus_id", "query", "direction", "address", "address_mask", "extended", "pattern", "pattern_mask", "anywhere", "in_response")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_MASK_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    PATTERN_MASK_FIELD_NUMBER: _ClassVar[int]
    ANYWHERE_FIELD_NUMBER: _ClassVar[int]
    IN_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    query: str
    direction: Direction
    address: int
    address_mask: int
    extended: bool
    pattern: bytes
    pattern_mask: bytes
    anywhere: bool
    in_response: bool
    def __init__(self, bus_id: _Optional[int] = ..., query: _Optional[str] = ..., direction: _Optional[_Union[Direction, str]] = ..., address: _Optional[int] = ..., address_mask: _Optional[int] = ..., extended: _Optional[bool] = ..., pattern: _Optional[bytes] = ..., pattern_mask: _Optional[bytes] = ..., anywhere: _Optional[bool] = ..., in_response: _Optional[bool] = ...) -> None: ...

class SequenceCondition(_message.Message):
    __slots__ = ("first", "second", "within_us", "second_absent")
    FIRST_FIELD_NUMBER: _ClassVar[int]
    SECOND_FIELD_NUMBER: _ClassVar[int]
    WITHIN_US_FIELD_NUMBER: _ClassVar[int]
    SECOND_ABSENT_FIELD_NUMBER: _ClassVar[int]
    first: TriggerCondition
    second: TriggerCondition
    within_us: int
    second_absent: bool
    def __init__(self, first: _Optional[_Union[TriggerCondition, _Mapping]] = ..., second: _Optional[_Union[TriggerCondition, _Mapping]] = ..., within_us: _Optional[int] = ..., second_absent: _Optional[bool] = ...) -> None: ...

class PwmCondition(_message.Message):
    __slots__ = ("pwm_id", "name", "test", "op", "duty")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TEST_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    name: str
    test: PwmTest
    op: Comparison
    duty: float
    def __init__(self, pwm_id: _Optional[int] = ..., name: _Optional[str] = ..., test: _Optional[_Union[PwmTest, str]] = ..., op: _Optional[_Union[Comparison, str]] = ..., duty: _Optional[float] = ...) -> None: ...

class PwmLegsCondition(_message.Message):
    __slots__ = ("legs",)
    LEGS_FIELD_NUMBER: _ClassVar[int]
    legs: _containers.RepeatedCompositeFieldContainer[PwmLegLevel]
    def __init__(self, legs: _Optional[_Iterable[_Union[PwmLegLevel, _Mapping]]] = ...) -> None: ...

class PwmLegLevel(_message.Message):
    __slots__ = ("pwm_id", "name", "state", "op")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    OP_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    name: str
    state: PwmLegState
    op: Comparison
    def __init__(self, pwm_id: _Optional[int] = ..., name: _Optional[str] = ..., state: _Optional[_Union[PwmLegState, str]] = ..., op: _Optional[_Union[Comparison, str]] = ...) -> None: ...

class TriggerChoice(_message.Message):
    __slots__ = ("trigger_id", "by_client")
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    BY_CLIENT_FIELD_NUMBER: _ClassVar[int]
    trigger_id: int
    by_client: str
    def __init__(self, trigger_id: _Optional[int] = ..., by_client: _Optional[str] = ...) -> None: ...

class TriggerView(_message.Message):
    __slots__ = ("trigger_id", "spec", "state", "armed_at_us", "fires", "last_fired_at_us", "ack", "description", "command_seq", "disarmed_by", "hold_at_us", "group_key")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ARMED: _ClassVar[TriggerView.State]
        FIRED: _ClassVar[TriggerView.State]
        HELD: _ClassVar[TriggerView.State]
        DISARMED: _ClassVar[TriggerView.State]
        REFUSED: _ClassVar[TriggerView.State]
    ARMED: TriggerView.State
    FIRED: TriggerView.State
    HELD: TriggerView.State
    DISARMED: TriggerView.State
    REFUSED: TriggerView.State
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEC_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ARMED_AT_US_FIELD_NUMBER: _ClassVar[int]
    FIRES_FIELD_NUMBER: _ClassVar[int]
    LAST_FIRED_AT_US_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    COMMAND_SEQ_FIELD_NUMBER: _ClassVar[int]
    DISARMED_BY_FIELD_NUMBER: _ClassVar[int]
    HOLD_AT_US_FIELD_NUMBER: _ClassVar[int]
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    trigger_id: int
    spec: TriggerSpec
    state: TriggerView.State
    armed_at_us: int
    fires: int
    last_fired_at_us: int
    ack: Ack
    description: str
    command_seq: int
    disarmed_by: str
    hold_at_us: int
    group_key: str
    def __init__(self, trigger_id: _Optional[int] = ..., spec: _Optional[_Union[TriggerSpec, _Mapping]] = ..., state: _Optional[_Union[TriggerView.State, str]] = ..., armed_at_us: _Optional[int] = ..., fires: _Optional[int] = ..., last_fired_at_us: _Optional[int] = ..., ack: _Optional[_Union[Ack, _Mapping]] = ..., description: _Optional[str] = ..., command_seq: _Optional[int] = ..., disarmed_by: _Optional[str] = ..., hold_at_us: _Optional[int] = ..., group_key: _Optional[str] = ...) -> None: ...

class TriggerList(_message.Message):
    __slots__ = ("triggers",)
    TRIGGERS_FIELD_NUMBER: _ClassVar[int]
    triggers: _containers.RepeatedCompositeFieldContainer[TriggerView]
    def __init__(self, triggers: _Optional[_Iterable[_Union[TriggerView, _Mapping]]] = ...) -> None: ...

class TriggerFired(_message.Message):
    __slots__ = ("trigger_id", "fire_n", "hold_at_us")
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    FIRE_N_FIELD_NUMBER: _ClassVar[int]
    HOLD_AT_US_FIELD_NUMBER: _ClassVar[int]
    trigger_id: int
    fire_n: int
    hold_at_us: int
    def __init__(self, trigger_id: _Optional[int] = ..., fire_n: _Optional[int] = ..., hold_at_us: _Optional[int] = ...) -> None: ...

class TriggerDisarmed(_message.Message):
    __slots__ = ("trigger_id", "by_client")
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    BY_CLIENT_FIELD_NUMBER: _ClassVar[int]
    trigger_id: int
    by_client: str
    def __init__(self, trigger_id: _Optional[int] = ..., by_client: _Optional[str] = ...) -> None: ...

class CurvePoint(_message.Message):
    __slots__ = ("sim_us", "value")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    value: float
    def __init__(self, sim_us: _Optional[int] = ..., value: _Optional[float] = ...) -> None: ...

class GapPoint(_message.Message):
    __slots__ = ("sim_us", "gap_us")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    GAP_US_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    gap_us: int
    def __init__(self, sim_us: _Optional[int] = ..., gap_us: _Optional[int] = ...) -> None: ...

class ViewPosition(_message.Message):
    __slots__ = ("epoch", "as_of_event_seq")
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    AS_OF_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    as_of_event_seq: int
    def __init__(self, epoch: _Optional[int] = ..., as_of_event_seq: _Optional[int] = ...) -> None: ...

class FaultView(_message.Message):
    __slots__ = ("kind", "title_text", "short_text", "bits", "registers", "stacked_at", "stacked_pc_text", "stacked_lr_text", "fault_address", "fault_address_text", "advice_text", "imprecise", "frames", "read_text", "at_us")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    BITS_FIELD_NUMBER: _ClassVar[int]
    REGISTERS_FIELD_NUMBER: _ClassVar[int]
    STACKED_AT_FIELD_NUMBER: _ClassVar[int]
    STACKED_PC_TEXT_FIELD_NUMBER: _ClassVar[int]
    STACKED_LR_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAULT_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FAULT_ADDRESS_TEXT_FIELD_NUMBER: _ClassVar[int]
    ADVICE_TEXT_FIELD_NUMBER: _ClassVar[int]
    IMPRECISE_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    READ_TEXT_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    kind: FaultKind
    title_text: str
    short_text: str
    bits: _containers.RepeatedCompositeFieldContainer[FaultBit]
    registers: FaultRegisters
    stacked_at: CodePlace
    stacked_pc_text: str
    stacked_lr_text: str
    fault_address: int
    fault_address_text: str
    advice_text: str
    imprecise: bool
    frames: _containers.RepeatedCompositeFieldContainer[DebugFrame]
    read_text: str
    at_us: int
    def __init__(self, kind: _Optional[_Union[FaultKind, str]] = ..., title_text: _Optional[str] = ..., short_text: _Optional[str] = ..., bits: _Optional[_Iterable[_Union[FaultBit, _Mapping]]] = ..., registers: _Optional[_Union[FaultRegisters, _Mapping]] = ..., stacked_at: _Optional[_Union[CodePlace, _Mapping]] = ..., stacked_pc_text: _Optional[str] = ..., stacked_lr_text: _Optional[str] = ..., fault_address: _Optional[int] = ..., fault_address_text: _Optional[str] = ..., advice_text: _Optional[str] = ..., imprecise: _Optional[bool] = ..., frames: _Optional[_Iterable[_Union[DebugFrame, _Mapping]]] = ..., read_text: _Optional[str] = ..., at_us: _Optional[int] = ...) -> None: ...

class FaultBit(_message.Message):
    __slots__ = ("register", "name", "text")
    REGISTER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    register: str
    name: str
    text: str
    def __init__(self, register: _Optional[str] = ..., name: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class FaultRegisters(_message.Message):
    __slots__ = ("cfsr", "hfsr", "dfsr", "mmfar", "bfar", "afsr", "exc_return", "stacked")
    CFSR_FIELD_NUMBER: _ClassVar[int]
    HFSR_FIELD_NUMBER: _ClassVar[int]
    DFSR_FIELD_NUMBER: _ClassVar[int]
    MMFAR_FIELD_NUMBER: _ClassVar[int]
    BFAR_FIELD_NUMBER: _ClassVar[int]
    AFSR_FIELD_NUMBER: _ClassVar[int]
    EXC_RETURN_FIELD_NUMBER: _ClassVar[int]
    STACKED_FIELD_NUMBER: _ClassVar[int]
    cfsr: int
    hfsr: int
    dfsr: int
    mmfar: int
    bfar: int
    afsr: int
    exc_return: int
    stacked: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, cfsr: _Optional[int] = ..., hfsr: _Optional[int] = ..., dfsr: _Optional[int] = ..., mmfar: _Optional[int] = ..., bfar: _Optional[int] = ..., afsr: _Optional[int] = ..., exc_return: _Optional[int] = ..., stacked: _Optional[_Iterable[int]] = ...) -> None: ...

class RegisterMap(_message.Message):
    __slots__ = ("source_text", "peripherals", "unavailable_text", "not_simulated_text")
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PERIPHERALS_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOT_SIMULATED_TEXT_FIELD_NUMBER: _ClassVar[int]
    source_text: str
    peripherals: _containers.RepeatedCompositeFieldContainer[PeripheralView]
    unavailable_text: str
    not_simulated_text: str
    def __init__(self, source_text: _Optional[str] = ..., peripherals: _Optional[_Iterable[_Union[PeripheralView, _Mapping]]] = ..., unavailable_text: _Optional[str] = ..., not_simulated_text: _Optional[str] = ...) -> None: ...

class PeripheralView(_message.Message):
    __slots__ = ("name", "group_name", "base_address", "description", "registers", "place_text", "unavailable_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    GROUP_NAME_FIELD_NUMBER: _ClassVar[int]
    BASE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    REGISTERS_FIELD_NUMBER: _ClassVar[int]
    PLACE_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    group_name: str
    base_address: int
    description: str
    registers: _containers.RepeatedCompositeFieldContainer[RegisterView]
    place_text: str
    unavailable_text: str
    def __init__(self, name: _Optional[str] = ..., group_name: _Optional[str] = ..., base_address: _Optional[int] = ..., description: _Optional[str] = ..., registers: _Optional[_Iterable[_Union[RegisterView, _Mapping]]] = ..., place_text: _Optional[str] = ..., unavailable_text: _Optional[str] = ...) -> None: ...

class RegisterView(_message.Message):
    __slots__ = ("register_id", "name", "address", "size_bits", "description", "access_text", "read_has_side_effect", "side_effect_text", "fields", "reset_value")
    REGISTER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SIZE_BITS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TEXT_FIELD_NUMBER: _ClassVar[int]
    READ_HAS_SIDE_EFFECT_FIELD_NUMBER: _ClassVar[int]
    SIDE_EFFECT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    RESET_VALUE_FIELD_NUMBER: _ClassVar[int]
    register_id: int
    name: str
    address: int
    size_bits: int
    description: str
    access_text: str
    read_has_side_effect: bool
    side_effect_text: str
    fields: _containers.RepeatedCompositeFieldContainer[FieldView]
    reset_value: int
    def __init__(self, register_id: _Optional[int] = ..., name: _Optional[str] = ..., address: _Optional[int] = ..., size_bits: _Optional[int] = ..., description: _Optional[str] = ..., access_text: _Optional[str] = ..., read_has_side_effect: _Optional[bool] = ..., side_effect_text: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[FieldView, _Mapping]]] = ..., reset_value: _Optional[int] = ...) -> None: ...

class FieldView(_message.Message):
    __slots__ = ("name", "bit_offset", "bit_width", "description", "access_text", "values")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BIT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    BIT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    name: str
    bit_offset: int
    bit_width: int
    description: str
    access_text: str
    values: _containers.RepeatedCompositeFieldContainer[Enumerator]
    def __init__(self, name: _Optional[str] = ..., bit_offset: _Optional[int] = ..., bit_width: _Optional[int] = ..., description: _Optional[str] = ..., access_text: _Optional[str] = ..., values: _Optional[_Iterable[_Union[Enumerator, _Mapping]]] = ...) -> None: ...

class RegisterRead(_message.Message):
    __slots__ = ("register_ids", "with_side_effects")
    REGISTER_IDS_FIELD_NUMBER: _ClassVar[int]
    WITH_SIDE_EFFECTS_FIELD_NUMBER: _ClassVar[int]
    register_ids: _containers.RepeatedScalarFieldContainer[int]
    with_side_effects: bool
    def __init__(self, register_ids: _Optional[_Iterable[int]] = ..., with_side_effects: _Optional[bool] = ...) -> None: ...

class RegisterValues(_message.Message):
    __slots__ = ("values", "at_us", "note")
    VALUES_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    values: _containers.RepeatedCompositeFieldContainer[RegisterValue]
    at_us: int
    note: str
    def __init__(self, values: _Optional[_Iterable[_Union[RegisterValue, _Mapping]]] = ..., at_us: _Optional[int] = ..., note: _Optional[str] = ...) -> None: ...

class RegisterValue(_message.Message):
    __slots__ = ("register_id", "raw", "display_value", "fields", "read", "problem_text", "poked", "poke_text")
    REGISTER_ID_FIELD_NUMBER: _ClassVar[int]
    RAW_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_VALUE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    READ_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    POKED_FIELD_NUMBER: _ClassVar[int]
    POKE_TEXT_FIELD_NUMBER: _ClassVar[int]
    register_id: int
    raw: int
    display_value: str
    fields: _containers.RepeatedCompositeFieldContainer[FieldValue]
    read: bool
    problem_text: str
    poked: bool
    poke_text: str
    def __init__(self, register_id: _Optional[int] = ..., raw: _Optional[int] = ..., display_value: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[FieldValue, _Mapping]]] = ..., read: _Optional[bool] = ..., problem_text: _Optional[str] = ..., poked: _Optional[bool] = ..., poke_text: _Optional[str] = ...) -> None: ...

class FieldValue(_message.Message):
    __slots__ = ("name", "value", "value_text", "chain_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    CHAIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: int
    value_text: str
    chain_text: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[int] = ..., value_text: _Optional[str] = ..., chain_text: _Optional[str] = ...) -> None: ...

class RttView(_message.Message):
    __slots__ = ("text", "found", "channels")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    text: str
    found: bool
    channels: _containers.RepeatedCompositeFieldContainer[RttChannelView]
    def __init__(self, text: _Optional[str] = ..., found: _Optional[bool] = ..., channels: _Optional[_Iterable[_Union[RttChannelView, _Mapping]]] = ...) -> None: ...

class RttChannelView(_message.Message):
    __slots__ = ("channel", "direction", "name", "size", "mode_text", "bytes", "text", "short_text", "no_down_text")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    MODE_TEXT_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    NO_DOWN_TEXT_FIELD_NUMBER: _ClassVar[int]
    channel: int
    direction: RttDirection
    name: str
    size: int
    mode_text: str
    bytes: int
    text: str
    short_text: str
    no_down_text: str
    def __init__(self, channel: _Optional[int] = ..., direction: _Optional[_Union[RttDirection, str]] = ..., name: _Optional[str] = ..., size: _Optional[int] = ..., mode_text: _Optional[str] = ..., bytes: _Optional[int] = ..., text: _Optional[str] = ..., short_text: _Optional[str] = ..., no_down_text: _Optional[str] = ...) -> None: ...

class RttWrite(_message.Message):
    __slots__ = ("channel", "data")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    channel: int
    data: bytes
    def __init__(self, channel: _Optional[int] = ..., data: _Optional[bytes] = ...) -> None: ...

class RttEvent(_message.Message):
    __slots__ = ("channel", "direction", "data")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    channel: int
    direction: RttDirection
    data: bytes
    def __init__(self, channel: _Optional[int] = ..., direction: _Optional[_Union[RttDirection, str]] = ..., data: _Optional[bytes] = ...) -> None: ...

class FlashFirmwareRequest(_message.Message):
    __slots__ = ("elf_path", "verify")
    ELF_PATH_FIELD_NUMBER: _ClassVar[int]
    VERIFY_FIELD_NUMBER: _ClassVar[int]
    elf_path: str
    verify: bool
    def __init__(self, elf_path: _Optional[str] = ..., verify: _Optional[bool] = ...) -> None: ...

class FlashFirmwareView(_message.Message):
    __slots__ = ("bytes", "took_text", "text")
    BYTES_FIELD_NUMBER: _ClassVar[int]
    TOOK_TEXT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    bytes: int
    took_text: str
    text: str
    def __init__(self, bytes: _Optional[int] = ..., took_text: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class FlashProgress(_message.Message):
    __slots__ = ("running", "phase_text", "fraction", "result_text", "failed", "took_text")
    RUNNING_FIELD_NUMBER: _ClassVar[int]
    PHASE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FRACTION_FIELD_NUMBER: _ClassVar[int]
    RESULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    TOOK_TEXT_FIELD_NUMBER: _ClassVar[int]
    running: bool
    phase_text: str
    fraction: float
    result_text: str
    failed: bool
    took_text: str
    def __init__(self, running: _Optional[bool] = ..., phase_text: _Optional[str] = ..., fraction: _Optional[float] = ..., result_text: _Optional[str] = ..., failed: _Optional[bool] = ..., took_text: _Optional[str] = ...) -> None: ...

class TargetView(_message.Message):
    __slots__ = ("chip", "probe_text", "core_state", "pc_text", "halt_reason_text", "time_base_text", "problem_text", "halted_at", "elf_path", "flash", "fault")
    CHIP_FIELD_NUMBER: _ClassVar[int]
    PROBE_TEXT_FIELD_NUMBER: _ClassVar[int]
    CORE_STATE_FIELD_NUMBER: _ClassVar[int]
    PC_TEXT_FIELD_NUMBER: _ClassVar[int]
    HALT_REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    TIME_BASE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    HALTED_AT_FIELD_NUMBER: _ClassVar[int]
    ELF_PATH_FIELD_NUMBER: _ClassVar[int]
    FLASH_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    chip: str
    probe_text: str
    core_state: CoreState
    pc_text: str
    halt_reason_text: str
    time_base_text: str
    problem_text: str
    halted_at: CodePlace
    elf_path: str
    flash: FlashProgress
    fault: FaultView
    def __init__(self, chip: _Optional[str] = ..., probe_text: _Optional[str] = ..., core_state: _Optional[_Union[CoreState, str]] = ..., pc_text: _Optional[str] = ..., halt_reason_text: _Optional[str] = ..., time_base_text: _Optional[str] = ..., problem_text: _Optional[str] = ..., halted_at: _Optional[_Union[CodePlace, _Mapping]] = ..., elf_path: _Optional[str] = ..., flash: _Optional[_Union[FlashProgress, _Mapping]] = ..., fault: _Optional[_Union[FaultView, _Mapping]] = ...) -> None: ...

class ResetRequest(_message.Message):
    __slots__ = ("cause", "when")
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    cause: ResetCause
    when: When
    def __init__(self, cause: _Optional[_Union[ResetCause, str]] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class LifeView(_message.Message):
    __slots__ = ("life", "image", "partition", "entered_by", "started_at_us", "ended_at_us", "ended_by", "cause", "text", "has_dump")
    LIFE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    ENTERED_BY_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_US_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_US_FIELD_NUMBER: _ClassVar[int]
    ENDED_BY_FIELD_NUMBER: _ClassVar[int]
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    HAS_DUMP_FIELD_NUMBER: _ClassVar[int]
    life: int
    image: str
    partition: str
    entered_by: EnteredBy
    started_at_us: int
    ended_at_us: int
    ended_by: LifeEndReason
    cause: ResetCause
    text: str
    has_dump: bool
    def __init__(self, life: _Optional[int] = ..., image: _Optional[str] = ..., partition: _Optional[str] = ..., entered_by: _Optional[_Union[EnteredBy, str]] = ..., started_at_us: _Optional[int] = ..., ended_at_us: _Optional[int] = ..., ended_by: _Optional[_Union[LifeEndReason, str]] = ..., cause: _Optional[_Union[ResetCause, str]] = ..., text: _Optional[str] = ..., has_dump: _Optional[bool] = ...) -> None: ...

class LifeList(_message.Message):
    __slots__ = ("lives", "resets", "last_cause_text", "running_text", "loop_finding", "lives_forgotten")
    LIVES_FIELD_NUMBER: _ClassVar[int]
    RESETS_FIELD_NUMBER: _ClassVar[int]
    LAST_CAUSE_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUNNING_TEXT_FIELD_NUMBER: _ClassVar[int]
    LOOP_FINDING_FIELD_NUMBER: _ClassVar[int]
    LIVES_FORGOTTEN_FIELD_NUMBER: _ClassVar[int]
    lives: _containers.RepeatedCompositeFieldContainer[LifeView]
    resets: int
    last_cause_text: str
    running_text: str
    loop_finding: str
    lives_forgotten: int
    def __init__(self, lives: _Optional[_Iterable[_Union[LifeView, _Mapping]]] = ..., resets: _Optional[int] = ..., last_cause_text: _Optional[str] = ..., running_text: _Optional[str] = ..., loop_finding: _Optional[str] = ..., lives_forgotten: _Optional[int] = ...) -> None: ...

class LifeChoice(_message.Message):
    __slots__ = ("life",)
    LIFE_FIELD_NUMBER: _ClassVar[int]
    life: int
    def __init__(self, life: _Optional[int] = ...) -> None: ...

class RetainedView(_message.Message):
    __slots__ = ("size", "content", "battery", "note")
    SIZE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    BATTERY_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    size: int
    content: bytes
    battery: bool
    note: str
    def __init__(self, size: _Optional[int] = ..., content: _Optional[bytes] = ..., battery: _Optional[bool] = ..., note: _Optional[str] = ...) -> None: ...

class RetainedWrite(_message.Message):
    __slots__ = ("offset", "data", "when")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    offset: int
    data: bytes
    when: When
    def __init__(self, offset: _Optional[int] = ..., data: _Optional[bytes] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class FlashRequest(_message.Message):
    __slots__ = ("offset", "length")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    offset: int
    length: int
    def __init__(self, offset: _Optional[int] = ..., length: _Optional[int] = ...) -> None: ...

class PartitionView(_message.Message):
    __slots__ = ("name", "offset", "size", "read_only", "header", "header_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    READ_ONLY_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    HEADER_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    offset: int
    size: int
    read_only: bool
    header: HeaderState
    header_text: str
    def __init__(self, name: _Optional[str] = ..., offset: _Optional[int] = ..., size: _Optional[int] = ..., read_only: _Optional[bool] = ..., header: _Optional[_Union[HeaderState, str]] = ..., header_text: _Optional[str] = ...) -> None: ...

class FlashView(_message.Message):
    __slots__ = ("base", "size", "sector_size", "word_size", "partitions", "offset", "content", "persist", "note", "written_sectors", "erased_value", "persist_text")
    BASE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    SECTOR_SIZE_FIELD_NUMBER: _ClassVar[int]
    WORD_SIZE_FIELD_NUMBER: _ClassVar[int]
    PARTITIONS_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    PERSIST_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_SECTORS_FIELD_NUMBER: _ClassVar[int]
    ERASED_VALUE_FIELD_NUMBER: _ClassVar[int]
    PERSIST_TEXT_FIELD_NUMBER: _ClassVar[int]
    base: int
    size: int
    sector_size: int
    word_size: int
    partitions: _containers.RepeatedCompositeFieldContainer[PartitionView]
    offset: int
    content: bytes
    persist: bool
    note: str
    written_sectors: _containers.RepeatedScalarFieldContainer[int]
    erased_value: int
    persist_text: str
    def __init__(self, base: _Optional[int] = ..., size: _Optional[int] = ..., sector_size: _Optional[int] = ..., word_size: _Optional[int] = ..., partitions: _Optional[_Iterable[_Union[PartitionView, _Mapping]]] = ..., offset: _Optional[int] = ..., content: _Optional[bytes] = ..., persist: _Optional[bool] = ..., note: _Optional[str] = ..., written_sectors: _Optional[_Iterable[int]] = ..., erased_value: _Optional[int] = ..., persist_text: _Optional[str] = ...) -> None: ...

class FlashWrite(_message.Message):
    __slots__ = ("offset", "partition", "data", "image", "image_file", "raw", "when")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FILE_FIELD_NUMBER: _ClassVar[int]
    RAW_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    offset: int
    partition: PartitionOffset
    data: bytes
    image: str
    image_file: str
    raw: bool
    when: When
    def __init__(self, offset: _Optional[int] = ..., partition: _Optional[_Union[PartitionOffset, _Mapping]] = ..., data: _Optional[bytes] = ..., image: _Optional[str] = ..., image_file: _Optional[str] = ..., raw: _Optional[bool] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class PartitionOffset(_message.Message):
    __slots__ = ("name", "offset")
    NAME_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    name: str
    offset: int
    def __init__(self, name: _Optional[str] = ..., offset: _Optional[int] = ...) -> None: ...

class FlashErase(_message.Message):
    __slots__ = ("whole", "partition", "sector", "when")
    WHOLE_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    SECTOR_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    whole: Empty
    partition: str
    sector: int
    when: When
    def __init__(self, whole: _Optional[_Union[Empty, _Mapping]] = ..., partition: _Optional[str] = ..., sector: _Optional[int] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class FlashContent(_message.Message):
    __slots__ = ("content",)
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    content: bytes
    def __init__(self, content: _Optional[bytes] = ...) -> None: ...

class ImageView(_message.Message):
    __slots__ = ("name", "variant", "identity_hex", "version_text", "payload_size", "built", "text", "ref", "origin_text", "last_life", "running", "run_text", "frozen_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VARIANT_FIELD_NUMBER: _ClassVar[int]
    IDENTITY_HEX_FIELD_NUMBER: _ClassVar[int]
    VERSION_TEXT_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_SIZE_FIELD_NUMBER: _ClassVar[int]
    BUILT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_LIFE_FIELD_NUMBER: _ClassVar[int]
    RUNNING_FIELD_NUMBER: _ClassVar[int]
    RUN_TEXT_FIELD_NUMBER: _ClassVar[int]
    FROZEN_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    variant: str
    identity_hex: str
    version_text: str
    payload_size: int
    built: bool
    text: str
    ref: str
    origin_text: str
    last_life: int
    running: bool
    run_text: str
    frozen_text: str
    def __init__(self, name: _Optional[str] = ..., variant: _Optional[str] = ..., identity_hex: _Optional[str] = ..., version_text: _Optional[str] = ..., payload_size: _Optional[int] = ..., built: _Optional[bool] = ..., text: _Optional[str] = ..., ref: _Optional[str] = ..., origin_text: _Optional[str] = ..., last_life: _Optional[int] = ..., running: _Optional[bool] = ..., run_text: _Optional[str] = ..., frozen_text: _Optional[str] = ...) -> None: ...

class ImageBreakRequest(_message.Message):
    __slots__ = ("pattern",)
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    pattern: str
    def __init__(self, pattern: _Optional[str] = ...) -> None: ...

class ImageBreakView(_message.Message):
    __slots__ = ("pattern", "hits", "life", "image", "from_image", "from_life", "jump_target", "text")
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    HITS_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    FROM_IMAGE_FIELD_NUMBER: _ClassVar[int]
    FROM_LIFE_FIELD_NUMBER: _ClassVar[int]
    JUMP_TARGET_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    pattern: str
    hits: int
    life: int
    image: str
    from_image: str
    from_life: int
    jump_target: int
    text: str
    def __init__(self, pattern: _Optional[str] = ..., hits: _Optional[int] = ..., life: _Optional[int] = ..., image: _Optional[str] = ..., from_image: _Optional[str] = ..., from_life: _Optional[int] = ..., jump_target: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class ImageList(_message.Message):
    __slots__ = ("images", "note")
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    images: _containers.RepeatedCompositeFieldContainer[ImageView]
    note: str
    def __init__(self, images: _Optional[_Iterable[_Union[ImageView, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class PowerCutRequest(_message.Message):
    __slots__ = ("after_bytes", "at", "during", "off_for_us", "seed", "disarm")
    AFTER_BYTES_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    DURING_FIELD_NUMBER: _ClassVar[int]
    OFF_FOR_US_FIELD_NUMBER: _ClassVar[int]
    SEED_FIELD_NUMBER: _ClassVar[int]
    DISARM_FIELD_NUMBER: _ClassVar[int]
    after_bytes: int
    at: When
    during: FlashActivity
    off_for_us: int
    seed: int
    disarm: bool
    def __init__(self, after_bytes: _Optional[int] = ..., at: _Optional[_Union[When, _Mapping]] = ..., during: _Optional[_Union[FlashActivity, str]] = ..., off_for_us: _Optional[int] = ..., seed: _Optional[int] = ..., disarm: _Optional[bool] = ...) -> None: ...

class BootStep(_message.Message):
    __slots__ = ("life", "image", "partition", "entered_by", "at_us", "ended_by", "text")
    LIFE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    PARTITION_FIELD_NUMBER: _ClassVar[int]
    ENTERED_BY_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    ENDED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    life: int
    image: str
    partition: str
    entered_by: EnteredBy
    at_us: int
    ended_by: LifeEndReason
    text: str
    def __init__(self, life: _Optional[int] = ..., image: _Optional[str] = ..., partition: _Optional[str] = ..., entered_by: _Optional[_Union[EnteredBy, str]] = ..., at_us: _Optional[int] = ..., ended_by: _Optional[_Union[LifeEndReason, str]] = ..., text: _Optional[str] = ...) -> None: ...

class BootChain(_message.Message):
    __slots__ = ("steps", "started_by", "text", "went", "started_by_text")
    STEPS_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    WENT_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    steps: _containers.RepeatedCompositeFieldContainer[BootStep]
    started_by: ResetCause
    text: str
    went: str
    started_by_text: str
    def __init__(self, steps: _Optional[_Iterable[_Union[BootStep, _Mapping]]] = ..., started_by: _Optional[_Union[ResetCause, str]] = ..., text: _Optional[str] = ..., went: _Optional[str] = ..., started_by_text: _Optional[str] = ...) -> None: ...

class BootChainView(_message.Message):
    __slots__ = ("chains", "note")
    CHAINS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    chains: _containers.RepeatedCompositeFieldContainer[BootChain]
    note: str
    def __init__(self, chains: _Optional[_Iterable[_Union[BootChain, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class OtpView(_message.Message):
    __slots__ = ("size", "content", "note")
    SIZE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    size: int
    content: bytes
    note: str
    def __init__(self, size: _Optional[int] = ..., content: _Optional[bytes] = ..., note: _Optional[str] = ...) -> None: ...

class OtpBurn(_message.Message):
    __slots__ = ("offset", "data", "when")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    offset: int
    data: bytes
    when: When
    def __init__(self, offset: _Optional[int] = ..., data: _Optional[bytes] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class LifeDumpView(_message.Message):
    __slots__ = ("life", "memory", "profile", "note")
    LIFE_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    life: LifeView
    memory: MemoryView
    profile: ProfileView
    note: str
    def __init__(self, life: _Optional[_Union[LifeView, _Mapping]] = ..., memory: _Optional[_Union[MemoryView, _Mapping]] = ..., profile: _Optional[_Union[ProfileView, _Mapping]] = ..., note: _Optional[str] = ...) -> None: ...

class InputFaultRequest(_message.Message):
    __slots__ = ("pin_id", "channel_id", "kind", "value", "until_restart")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNTIL_RESTART_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    channel_id: int
    kind: InputFaultKind
    value: float
    until_restart: bool
    def __init__(self, pin_id: _Optional[int] = ..., channel_id: _Optional[int] = ..., kind: _Optional[_Union[InputFaultKind, str]] = ..., value: _Optional[float] = ..., until_restart: _Optional[bool] = ...) -> None: ...

class InputFaultOffer(_message.Message):
    __slots__ = ("kind", "text", "value", "needs_value", "hint_text")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    NEEDS_VALUE_FIELD_NUMBER: _ClassVar[int]
    HINT_TEXT_FIELD_NUMBER: _ClassVar[int]
    kind: InputFaultKind
    text: str
    value: float
    needs_value: bool
    hint_text: str
    def __init__(self, kind: _Optional[_Union[InputFaultKind, str]] = ..., text: _Optional[str] = ..., value: _Optional[float] = ..., needs_value: _Optional[bool] = ..., hint_text: _Optional[str] = ...) -> None: ...

class InputFaultView(_message.Message):
    __slots__ = ("kind", "text", "value", "since_us", "since_text", "until_restart")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    SINCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNTIL_RESTART_FIELD_NUMBER: _ClassVar[int]
    kind: InputFaultKind
    text: str
    value: float
    since_us: int
    since_text: str
    until_restart: bool
    def __init__(self, kind: _Optional[_Union[InputFaultKind, str]] = ..., text: _Optional[str] = ..., value: _Optional[float] = ..., since_us: _Optional[int] = ..., since_text: _Optional[str] = ..., until_restart: _Optional[bool] = ...) -> None: ...

class PinView(_message.Message):
    __slots__ = ("pin_id", "name", "direction", "level", "is_active", "is_drivable", "polarity", "drive_text", "last_writer_text", "last_written_us", "last_writer_node_key", "is_driven_by_graph", "set_by_text", "open_drain", "pull_text", "drivers_text", "floating", "fault_offers", "fault", "no_fault_text")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    IS_DRIVABLE_FIELD_NUMBER: _ClassVar[int]
    POLARITY_FIELD_NUMBER: _ClassVar[int]
    DRIVE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITTEN_US_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    IS_DRIVEN_BY_GRAPH_FIELD_NUMBER: _ClassVar[int]
    SET_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    OPEN_DRAIN_FIELD_NUMBER: _ClassVar[int]
    PULL_TEXT_FIELD_NUMBER: _ClassVar[int]
    DRIVERS_TEXT_FIELD_NUMBER: _ClassVar[int]
    FLOATING_FIELD_NUMBER: _ClassVar[int]
    FAULT_OFFERS_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    NO_FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    name: str
    direction: str
    level: str
    is_active: bool
    is_drivable: bool
    polarity: str
    drive_text: str
    last_writer_text: str
    last_written_us: int
    last_writer_node_key: str
    is_driven_by_graph: bool
    set_by_text: str
    open_drain: bool
    pull_text: str
    drivers_text: str
    floating: bool
    fault_offers: _containers.RepeatedCompositeFieldContainer[InputFaultOffer]
    fault: InputFaultView
    no_fault_text: str
    def __init__(self, pin_id: _Optional[int] = ..., name: _Optional[str] = ..., direction: _Optional[str] = ..., level: _Optional[str] = ..., is_active: _Optional[bool] = ..., is_drivable: _Optional[bool] = ..., polarity: _Optional[str] = ..., drive_text: _Optional[str] = ..., last_writer_text: _Optional[str] = ..., last_written_us: _Optional[int] = ..., last_writer_node_key: _Optional[str] = ..., is_driven_by_graph: _Optional[bool] = ..., set_by_text: _Optional[str] = ..., open_drain: _Optional[bool] = ..., pull_text: _Optional[str] = ..., drivers_text: _Optional[str] = ..., floating: _Optional[bool] = ..., fault_offers: _Optional[_Iterable[_Union[InputFaultOffer, _Mapping]]] = ..., fault: _Optional[_Union[InputFaultView, _Mapping]] = ..., no_fault_text: _Optional[str] = ...) -> None: ...

class SimulationView(_message.Message):
    __slots__ = ("sim_us", "pins")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    pins: _containers.RepeatedCompositeFieldContainer[PinView]
    def __init__(self, sim_us: _Optional[int] = ..., pins: _Optional[_Iterable[_Union[PinView, _Mapping]]] = ...) -> None: ...

class SignalView(_message.Message):
    __slots__ = ("waveform", "amplitude", "offset", "frequency_hz", "phase_degrees", "duty", "low", "high", "rectification", "sweep_from_hz", "sweep_to_hz", "sweep_seconds", "sweep_spacing", "sweep_end", "table_times", "table_values", "table_between", "table_end", "table_time_scale")
    WAVEFORM_FIELD_NUMBER: _ClassVar[int]
    AMPLITUDE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_HZ_FIELD_NUMBER: _ClassVar[int]
    PHASE_DEGREES_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    LOW_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    RECTIFICATION_FIELD_NUMBER: _ClassVar[int]
    SWEEP_FROM_HZ_FIELD_NUMBER: _ClassVar[int]
    SWEEP_TO_HZ_FIELD_NUMBER: _ClassVar[int]
    SWEEP_SECONDS_FIELD_NUMBER: _ClassVar[int]
    SWEEP_SPACING_FIELD_NUMBER: _ClassVar[int]
    SWEEP_END_FIELD_NUMBER: _ClassVar[int]
    TABLE_TIMES_FIELD_NUMBER: _ClassVar[int]
    TABLE_VALUES_FIELD_NUMBER: _ClassVar[int]
    TABLE_BETWEEN_FIELD_NUMBER: _ClassVar[int]
    TABLE_END_FIELD_NUMBER: _ClassVar[int]
    TABLE_TIME_SCALE_FIELD_NUMBER: _ClassVar[int]
    waveform: str
    amplitude: float
    offset: float
    frequency_hz: float
    phase_degrees: float
    duty: float
    low: float
    high: float
    rectification: str
    sweep_from_hz: float
    sweep_to_hz: float
    sweep_seconds: float
    sweep_spacing: str
    sweep_end: str
    table_times: _containers.RepeatedScalarFieldContainer[float]
    table_values: _containers.RepeatedScalarFieldContainer[float]
    table_between: str
    table_end: str
    table_time_scale: float
    def __init__(self, waveform: _Optional[str] = ..., amplitude: _Optional[float] = ..., offset: _Optional[float] = ..., frequency_hz: _Optional[float] = ..., phase_degrees: _Optional[float] = ..., duty: _Optional[float] = ..., low: _Optional[float] = ..., high: _Optional[float] = ..., rectification: _Optional[str] = ..., sweep_from_hz: _Optional[float] = ..., sweep_to_hz: _Optional[float] = ..., sweep_seconds: _Optional[float] = ..., sweep_spacing: _Optional[str] = ..., sweep_end: _Optional[str] = ..., table_times: _Optional[_Iterable[float]] = ..., table_values: _Optional[_Iterable[float]] = ..., table_between: _Optional[str] = ..., table_end: _Optional[str] = ..., table_time_scale: _Optional[float] = ...) -> None: ...

class ChannelView(_message.Message):
    __slots__ = ("channel_id", "name", "unit", "direction", "value", "is_drivable", "signal", "is_silent", "display_value", "is_driven_by_graph", "is_settable", "settable_text", "value_text", "last_writer_text", "last_written_us", "last_writer_node_key", "read_period_us", "read_period_text", "bus_signal", "fault_offers", "fault", "no_fault_text")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    IS_DRIVABLE_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    IS_SILENT_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_VALUE_FIELD_NUMBER: _ClassVar[int]
    IS_DRIVEN_BY_GRAPH_FIELD_NUMBER: _ClassVar[int]
    IS_SETTABLE_FIELD_NUMBER: _ClassVar[int]
    SETTABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITTEN_US_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    READ_PERIOD_US_FIELD_NUMBER: _ClassVar[int]
    READ_PERIOD_TEXT_FIELD_NUMBER: _ClassVar[int]
    BUS_SIGNAL_FIELD_NUMBER: _ClassVar[int]
    FAULT_OFFERS_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    NO_FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    name: str
    unit: str
    direction: str
    value: float
    is_drivable: bool
    signal: SignalView
    is_silent: bool
    display_value: str
    is_driven_by_graph: bool
    is_settable: bool
    settable_text: str
    value_text: str
    last_writer_text: str
    last_written_us: int
    last_writer_node_key: str
    read_period_us: int
    read_period_text: str
    bus_signal: BusSignalSource
    fault_offers: _containers.RepeatedCompositeFieldContainer[InputFaultOffer]
    fault: InputFaultView
    no_fault_text: str
    def __init__(self, channel_id: _Optional[int] = ..., name: _Optional[str] = ..., unit: _Optional[str] = ..., direction: _Optional[str] = ..., value: _Optional[float] = ..., is_drivable: _Optional[bool] = ..., signal: _Optional[_Union[SignalView, _Mapping]] = ..., is_silent: _Optional[bool] = ..., display_value: _Optional[str] = ..., is_driven_by_graph: _Optional[bool] = ..., is_settable: _Optional[bool] = ..., settable_text: _Optional[str] = ..., value_text: _Optional[str] = ..., last_writer_text: _Optional[str] = ..., last_written_us: _Optional[int] = ..., last_writer_node_key: _Optional[str] = ..., read_period_us: _Optional[int] = ..., read_period_text: _Optional[str] = ..., bus_signal: _Optional[_Union[BusSignalSource, _Mapping]] = ..., fault_offers: _Optional[_Iterable[_Union[InputFaultOffer, _Mapping]]] = ..., fault: _Optional[_Union[InputFaultView, _Mapping]] = ..., no_fault_text: _Optional[str] = ...) -> None: ...

class BusSignalSource(_message.Message):
    __slots__ = ("decoder_id", "bus_id", "message_name", "signal_name", "address", "extended", "minimum", "maximum", "multiplex_text", "decimals")
    DECODER_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_FIELD_NUMBER: _ClassVar[int]
    MULTIPLEX_TEXT_FIELD_NUMBER: _ClassVar[int]
    DECIMALS_FIELD_NUMBER: _ClassVar[int]
    decoder_id: int
    bus_id: int
    message_name: str
    signal_name: str
    address: int
    extended: bool
    minimum: float
    maximum: float
    multiplex_text: str
    decimals: int
    def __init__(self, decoder_id: _Optional[int] = ..., bus_id: _Optional[int] = ..., message_name: _Optional[str] = ..., signal_name: _Optional[str] = ..., address: _Optional[int] = ..., extended: _Optional[bool] = ..., minimum: _Optional[float] = ..., maximum: _Optional[float] = ..., multiplex_text: _Optional[str] = ..., decimals: _Optional[int] = ...) -> None: ...

class ChannelList(_message.Message):
    __slots__ = ("channels",)
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    channels: _containers.RepeatedCompositeFieldContainer[ChannelView]
    def __init__(self, channels: _Optional[_Iterable[_Union[ChannelView, _Mapping]]] = ...) -> None: ...

class ListBusDecodersRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AddBusDecoderRequest(_message.Message):
    __slots__ = ("bus_id", "path", "direction", "messages", "prefix", "replaces_decoder_id")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    REPLACES_DECODER_ID_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    path: str
    direction: BusDecoderDirection
    messages: _containers.RepeatedScalarFieldContainer[str]
    prefix: str
    replaces_decoder_id: int
    def __init__(self, bus_id: _Optional[int] = ..., path: _Optional[str] = ..., direction: _Optional[_Union[BusDecoderDirection, str]] = ..., messages: _Optional[_Iterable[str]] = ..., prefix: _Optional[str] = ..., replaces_decoder_id: _Optional[int] = ...) -> None: ...

class RemoveBusDecoderRequest(_message.Message):
    __slots__ = ("decoder_id",)
    DECODER_ID_FIELD_NUMBER: _ClassVar[int]
    decoder_id: int
    def __init__(self, decoder_id: _Optional[int] = ...) -> None: ...

class BusDecoderView(_message.Message):
    __slots__ = ("decoder_id", "bus_id", "path", "direction", "from_definition", "channel_ids", "decoded_frames", "unknown_frames", "short_frames", "text", "messages", "prefix", "state")
    DECODER_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    FROM_DEFINITION_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    DECODED_FRAMES_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN_FRAMES_FIELD_NUMBER: _ClassVar[int]
    SHORT_FRAMES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    decoder_id: int
    bus_id: int
    path: str
    direction: BusDecoderDirection
    from_definition: bool
    channel_ids: _containers.RepeatedScalarFieldContainer[int]
    decoded_frames: int
    unknown_frames: int
    short_frames: int
    text: str
    messages: _containers.RepeatedScalarFieldContainer[str]
    prefix: str
    state: BusDecoderState
    def __init__(self, decoder_id: _Optional[int] = ..., bus_id: _Optional[int] = ..., path: _Optional[str] = ..., direction: _Optional[_Union[BusDecoderDirection, str]] = ..., from_definition: _Optional[bool] = ..., channel_ids: _Optional[_Iterable[int]] = ..., decoded_frames: _Optional[int] = ..., unknown_frames: _Optional[int] = ..., short_frames: _Optional[int] = ..., text: _Optional[str] = ..., messages: _Optional[_Iterable[str]] = ..., prefix: _Optional[str] = ..., state: _Optional[_Union[BusDecoderState, str]] = ...) -> None: ...

class BusDecoderList(_message.Message):
    __slots__ = ("decoders", "revision")
    DECODERS_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    decoders: _containers.RepeatedCompositeFieldContainer[BusDecoderView]
    revision: int
    def __init__(self, decoders: _Optional[_Iterable[_Union[BusDecoderView, _Mapping]]] = ..., revision: _Optional[int] = ...) -> None: ...

class BusDecoderReply(_message.Message):
    __slots__ = ("accepted", "refusal_text", "decoder")
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    DECODER_FIELD_NUMBER: _ClassVar[int]
    accepted: bool
    refusal_text: str
    decoder: BusDecoderView
    def __init__(self, accepted: _Optional[bool] = ..., refusal_text: _Optional[str] = ..., decoder: _Optional[_Union[BusDecoderView, _Mapping]] = ...) -> None: ...

class SignalRequest(_message.Message):
    __slots__ = ("channel_id", "signal", "when")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    signal: SignalView
    when: When
    def __init__(self, channel_id: _Optional[int] = ..., signal: _Optional[_Union[SignalView, _Mapping]] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class SignalBlockCatalogue(_message.Message):
    __slots__ = ("kinds",)
    KINDS_FIELD_NUMBER: _ClassVar[int]
    kinds: _containers.RepeatedCompositeFieldContainer[SignalBlockKind]
    def __init__(self, kinds: _Optional[_Iterable[_Union[SignalBlockKind, _Mapping]]] = ...) -> None: ...

class SignalBlockKind(_message.Message):
    __slots__ = ("kind", "category", "category_text", "display_name", "description", "search_words", "inputs", "outputs", "is_pro", "is_locked", "locked_text", "settings", "summary_text", "recipe", "negated_inputs")
    KIND_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SEARCH_WORDS_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    IS_PRO_FIELD_NUMBER: _ClassVar[int]
    IS_LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    RECIPE_FIELD_NUMBER: _ClassVar[int]
    NEGATED_INPUTS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    category: str
    category_text: str
    display_name: str
    description: str
    search_words: _containers.RepeatedScalarFieldContainer[str]
    inputs: _containers.RepeatedCompositeFieldContainer[SignalPortView]
    outputs: _containers.RepeatedCompositeFieldContainer[SignalPortView]
    is_pro: bool
    is_locked: bool
    locked_text: str
    settings: _containers.RepeatedCompositeFieldContainer[WaveformFieldView]
    summary_text: str
    recipe: str
    negated_inputs: _containers.RepeatedScalarFieldContainer[bool]
    def __init__(self, kind: _Optional[str] = ..., category: _Optional[str] = ..., category_text: _Optional[str] = ..., display_name: _Optional[str] = ..., description: _Optional[str] = ..., search_words: _Optional[_Iterable[str]] = ..., inputs: _Optional[_Iterable[_Union[SignalPortView, _Mapping]]] = ..., outputs: _Optional[_Iterable[_Union[SignalPortView, _Mapping]]] = ..., is_pro: _Optional[bool] = ..., is_locked: _Optional[bool] = ..., locked_text: _Optional[str] = ..., settings: _Optional[_Iterable[_Union[WaveformFieldView, _Mapping]]] = ..., summary_text: _Optional[str] = ..., recipe: _Optional[str] = ..., negated_inputs: _Optional[_Iterable[bool]] = ...) -> None: ...

class SignalPortView(_message.Message):
    __slots__ = ("name", "is_level", "is_optional", "grows")
    NAME_FIELD_NUMBER: _ClassVar[int]
    IS_LEVEL_FIELD_NUMBER: _ClassVar[int]
    IS_OPTIONAL_FIELD_NUMBER: _ClassVar[int]
    GROWS_FIELD_NUMBER: _ClassVar[int]
    name: str
    is_level: bool
    is_optional: bool
    grows: bool
    def __init__(self, name: _Optional[str] = ..., is_level: _Optional[bool] = ..., is_optional: _Optional[bool] = ..., grows: _Optional[bool] = ...) -> None: ...

class WaveformView(_message.Message):
    __slots__ = ("name", "display_name", "is_alternating", "is_periodic", "fields", "linkable_fields", "search_words", "description", "is_locked", "locked_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    IS_ALTERNATING_FIELD_NUMBER: _ClassVar[int]
    IS_PERIODIC_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    LINKABLE_FIELDS_FIELD_NUMBER: _ClassVar[int]
    SEARCH_WORDS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    IS_LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    display_name: str
    is_alternating: bool
    is_periodic: bool
    fields: _containers.RepeatedCompositeFieldContainer[WaveformFieldView]
    linkable_fields: _containers.RepeatedScalarFieldContainer[str]
    search_words: _containers.RepeatedScalarFieldContainer[str]
    description: str
    is_locked: bool
    locked_text: str
    def __init__(self, name: _Optional[str] = ..., display_name: _Optional[str] = ..., is_alternating: _Optional[bool] = ..., is_periodic: _Optional[bool] = ..., fields: _Optional[_Iterable[_Union[WaveformFieldView, _Mapping]]] = ..., linkable_fields: _Optional[_Iterable[str]] = ..., search_words: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., is_locked: _Optional[bool] = ..., locked_text: _Optional[str] = ...) -> None: ...

class WaveformFieldView(_message.Message):
    __slots__ = ("name", "label", "unit", "kind", "options", "default_value", "default_option", "shown_scale", "port_name", "linked_word", "description")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_NUMBER: _ClassVar[WaveformFieldView.Kind]
        KIND_CHOICE: _ClassVar[WaveformFieldView.Kind]
        KIND_TABLE: _ClassVar[WaveformFieldView.Kind]
    KIND_NUMBER: WaveformFieldView.Kind
    KIND_CHOICE: WaveformFieldView.Kind
    KIND_TABLE: WaveformFieldView.Kind
    NAME_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_OPTION_FIELD_NUMBER: _ClassVar[int]
    SHOWN_SCALE_FIELD_NUMBER: _ClassVar[int]
    PORT_NAME_FIELD_NUMBER: _ClassVar[int]
    LINKED_WORD_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    name: str
    label: str
    unit: str
    kind: WaveformFieldView.Kind
    options: _containers.RepeatedCompositeFieldContainer[WaveformOptionView]
    default_value: float
    default_option: str
    shown_scale: float
    port_name: str
    linked_word: str
    description: str
    def __init__(self, name: _Optional[str] = ..., label: _Optional[str] = ..., unit: _Optional[str] = ..., kind: _Optional[_Union[WaveformFieldView.Kind, str]] = ..., options: _Optional[_Iterable[_Union[WaveformOptionView, _Mapping]]] = ..., default_value: _Optional[float] = ..., default_option: _Optional[str] = ..., shown_scale: _Optional[float] = ..., port_name: _Optional[str] = ..., linked_word: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class WaveformOptionView(_message.Message):
    __slots__ = ("value", "label")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    value: str
    label: str
    def __init__(self, value: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class SignalInputRequest(_message.Message):
    __slots__ = ("node", "output")
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    node: str
    output: int
    def __init__(self, node: _Optional[str] = ..., output: _Optional[int] = ...) -> None: ...

class SignalNodeRequest(_message.Message):
    __slots__ = ("key", "kind", "signal", "source", "inputs", "model", "parameters", "interpreted", "value", "parameter_sources", "block", "group_key", "compare", "linked_fields", "sample", "hold_pulses", "label", "switched_off", "title", "negated_inputs", "limit", "slew", "delay", "probe_outputs")
    class ParametersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...
    class ParameterSourcesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    KEY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    INTERPRETED_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    PARAMETER_SOURCES_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    COMPARE_FIELD_NUMBER: _ClassVar[int]
    LINKED_FIELDS_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_FIELD_NUMBER: _ClassVar[int]
    HOLD_PULSES_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    SWITCHED_OFF_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    NEGATED_INPUTS_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    SLEW_FIELD_NUMBER: _ClassVar[int]
    DELAY_FIELD_NUMBER: _ClassVar[int]
    PROBE_OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    key: str
    kind: str
    signal: SignalView
    source: int
    inputs: _containers.RepeatedCompositeFieldContainer[SignalInputRequest]
    model: str
    parameters: _containers.ScalarMap[str, float]
    interpreted: bool
    value: float
    parameter_sources: _containers.ScalarMap[str, str]
    block: ChainBlockRequest
    group_key: str
    compare: CompareSettings
    linked_fields: _containers.RepeatedScalarFieldContainer[str]
    sample: SampleSettings
    hold_pulses: bool
    label: str
    switched_off: bool
    title: str
    negated_inputs: _containers.RepeatedScalarFieldContainer[bool]
    limit: LimitSettings
    slew: SlewSettings
    delay: UnitDelaySettings
    probe_outputs: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, key: _Optional[str] = ..., kind: _Optional[str] = ..., signal: _Optional[_Union[SignalView, _Mapping]] = ..., source: _Optional[int] = ..., inputs: _Optional[_Iterable[_Union[SignalInputRequest, _Mapping]]] = ..., model: _Optional[str] = ..., parameters: _Optional[_Mapping[str, float]] = ..., interpreted: _Optional[bool] = ..., value: _Optional[float] = ..., parameter_sources: _Optional[_Mapping[str, str]] = ..., block: _Optional[_Union[ChainBlockRequest, _Mapping]] = ..., group_key: _Optional[str] = ..., compare: _Optional[_Union[CompareSettings, _Mapping]] = ..., linked_fields: _Optional[_Iterable[str]] = ..., sample: _Optional[_Union[SampleSettings, _Mapping]] = ..., hold_pulses: _Optional[bool] = ..., label: _Optional[str] = ..., switched_off: _Optional[bool] = ..., title: _Optional[str] = ..., negated_inputs: _Optional[_Iterable[bool]] = ..., limit: _Optional[_Union[LimitSettings, _Mapping]] = ..., slew: _Optional[_Union[SlewSettings, _Mapping]] = ..., delay: _Optional[_Union[UnitDelaySettings, _Mapping]] = ..., probe_outputs: _Optional[_Iterable[str]] = ...) -> None: ...

class LimitSettings(_message.Message):
    __slots__ = ("low", "high", "low_linked", "high_linked")
    LOW_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    LOW_LINKED_FIELD_NUMBER: _ClassVar[int]
    HIGH_LINKED_FIELD_NUMBER: _ClassVar[int]
    low: float
    high: float
    low_linked: bool
    high_linked: bool
    def __init__(self, low: _Optional[float] = ..., high: _Optional[float] = ..., low_linked: _Optional[bool] = ..., high_linked: _Optional[bool] = ...) -> None: ...

class SlewSettings(_message.Message):
    __slots__ = ("rise", "fall")
    RISE_FIELD_NUMBER: _ClassVar[int]
    FALL_FIELD_NUMBER: _ClassVar[int]
    rise: float
    fall: float
    def __init__(self, rise: _Optional[float] = ..., fall: _Optional[float] = ...) -> None: ...

class SignalLabelRequest(_message.Message):
    __slots__ = ("name", "fallback")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FALLBACK_FIELD_NUMBER: _ClassVar[int]
    name: str
    fallback: float
    def __init__(self, name: _Optional[str] = ..., fallback: _Optional[float] = ...) -> None: ...

class SampleSettings(_message.Message):
    __slots__ = ("mode", "initial")
    MODE_FIELD_NUMBER: _ClassVar[int]
    INITIAL_FIELD_NUMBER: _ClassVar[int]
    mode: str
    initial: float
    def __init__(self, mode: _Optional[str] = ..., initial: _Optional[float] = ...) -> None: ...

class UnitDelaySettings(_message.Message):
    __slots__ = ("step_us", "initial")
    STEP_US_FIELD_NUMBER: _ClassVar[int]
    INITIAL_FIELD_NUMBER: _ClassVar[int]
    step_us: int
    initial: float
    def __init__(self, step_us: _Optional[int] = ..., initial: _Optional[float] = ...) -> None: ...

class SampleAction(_message.Message):
    __slots__ = ("node_key",)
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    node_key: str
    def __init__(self, node_key: _Optional[str] = ...) -> None: ...

class CompareSettings(_message.Message):
    __slots__ = ("level", "hysteresis", "below", "linked", "check_us")
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    HYSTERESIS_FIELD_NUMBER: _ClassVar[int]
    BELOW_FIELD_NUMBER: _ClassVar[int]
    LINKED_FIELD_NUMBER: _ClassVar[int]
    CHECK_US_FIELD_NUMBER: _ClassVar[int]
    level: float
    hysteresis: float
    below: bool
    linked: bool
    check_us: int
    def __init__(self, level: _Optional[float] = ..., hysteresis: _Optional[float] = ..., below: _Optional[bool] = ..., linked: _Optional[bool] = ..., check_us: _Optional[int] = ...) -> None: ...

class ModelParameterView(_message.Message):
    __slots__ = ("name", "default_value", "unit", "lowest", "highest", "description", "value_text", "tolerance_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VALUE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOLERANCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    default_value: float
    unit: str
    lowest: float
    highest: float
    description: str
    value_text: str
    tolerance_text: str
    def __init__(self, name: _Optional[str] = ..., default_value: _Optional[float] = ..., unit: _Optional[str] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ..., description: _Optional[str] = ..., value_text: _Optional[str] = ..., tolerance_text: _Optional[str] = ...) -> None: ...

class ModelView(_message.Message):
    __slots__ = ("name", "description", "inputs", "outputs", "parameters", "step_us", "source", "problem", "kind", "execution", "execution_label", "execution_reason", "state_names", "origin", "origin_label", "stands_in_for", "group", "keywords", "edge_outputs", "edges_text", "gate_inputs", "gates_text", "package")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    STEP_US_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_LABEL_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_REASON_FIELD_NUMBER: _ClassVar[int]
    STATE_NAMES_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_LABEL_FIELD_NUMBER: _ClassVar[int]
    STANDS_IN_FOR_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    KEYWORDS_FIELD_NUMBER: _ClassVar[int]
    EDGE_OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    EDGES_TEXT_FIELD_NUMBER: _ClassVar[int]
    GATE_INPUTS_FIELD_NUMBER: _ClassVar[int]
    GATES_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_FIELD_NUMBER: _ClassVar[int]
    name: str
    description: str
    inputs: _containers.RepeatedScalarFieldContainer[str]
    outputs: _containers.RepeatedScalarFieldContainer[str]
    parameters: _containers.RepeatedCompositeFieldContainer[ModelParameterView]
    step_us: int
    source: str
    problem: str
    kind: str
    execution: str
    execution_label: str
    execution_reason: str
    state_names: _containers.RepeatedScalarFieldContainer[str]
    origin: str
    origin_label: str
    stands_in_for: str
    group: str
    keywords: _containers.RepeatedScalarFieldContainer[str]
    edge_outputs: _containers.RepeatedScalarFieldContainer[str]
    edges_text: str
    gate_inputs: _containers.RepeatedScalarFieldContainer[str]
    gates_text: str
    package: str
    def __init__(self, name: _Optional[str] = ..., description: _Optional[str] = ..., inputs: _Optional[_Iterable[str]] = ..., outputs: _Optional[_Iterable[str]] = ..., parameters: _Optional[_Iterable[_Union[ModelParameterView, _Mapping]]] = ..., step_us: _Optional[int] = ..., source: _Optional[str] = ..., problem: _Optional[str] = ..., kind: _Optional[str] = ..., execution: _Optional[str] = ..., execution_label: _Optional[str] = ..., execution_reason: _Optional[str] = ..., state_names: _Optional[_Iterable[str]] = ..., origin: _Optional[str] = ..., origin_label: _Optional[str] = ..., stands_in_for: _Optional[str] = ..., group: _Optional[str] = ..., keywords: _Optional[_Iterable[str]] = ..., edge_outputs: _Optional[_Iterable[str]] = ..., edges_text: _Optional[str] = ..., gate_inputs: _Optional[_Iterable[str]] = ..., gates_text: _Optional[str] = ..., package: _Optional[str] = ...) -> None: ...

class ModelNodeChoice(_message.Message):
    __slots__ = ("node", "when")
    NODE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    node: str
    when: When
    def __init__(self, node: _Optional[str] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class ModelStateView(_message.Message):
    __slots__ = ("name", "value", "value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    value_text: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class ModelNodeView(_message.Message):
    __slots__ = ("node", "execution", "execution_label", "execution_reason", "fault", "state", "parameters")
    class ParametersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...
    NODE_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_LABEL_FIELD_NUMBER: _ClassVar[int]
    EXECUTION_REASON_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    node: str
    execution: str
    execution_label: str
    execution_reason: str
    fault: str
    state: _containers.RepeatedCompositeFieldContainer[ModelStateView]
    parameters: _containers.ScalarMap[str, float]
    def __init__(self, node: _Optional[str] = ..., execution: _Optional[str] = ..., execution_label: _Optional[str] = ..., execution_reason: _Optional[str] = ..., fault: _Optional[str] = ..., state: _Optional[_Iterable[_Union[ModelStateView, _Mapping]]] = ..., parameters: _Optional[_Mapping[str, float]] = ...) -> None: ...

class SignalGraphView(_message.Message):
    __slots__ = ("models", "probes", "values", "pin_targets", "nodes", "node_states", "labels", "capacity", "liveness_fault")
    MODELS_FIELD_NUMBER: _ClassVar[int]
    PROBES_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    PIN_TARGETS_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    NODE_STATES_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_FIELD_NUMBER: _ClassVar[int]
    LIVENESS_FAULT_FIELD_NUMBER: _ClassVar[int]
    models: _containers.RepeatedCompositeFieldContainer[ModelNodeView]
    probes: _containers.RepeatedCompositeFieldContainer[ProbeView]
    values: _containers.RepeatedCompositeFieldContainer[GraphValueView]
    pin_targets: _containers.RepeatedCompositeFieldContainer[PinTargetView]
    nodes: _containers.RepeatedCompositeFieldContainer[SignalNodeView]
    node_states: _containers.RepeatedCompositeFieldContainer[SignalNodeStateView]
    labels: _containers.RepeatedCompositeFieldContainer[SignalLabelView]
    capacity: SignalCapacityView
    liveness_fault: str
    def __init__(self, models: _Optional[_Iterable[_Union[ModelNodeView, _Mapping]]] = ..., probes: _Optional[_Iterable[_Union[ProbeView, _Mapping]]] = ..., values: _Optional[_Iterable[_Union[GraphValueView, _Mapping]]] = ..., pin_targets: _Optional[_Iterable[_Union[PinTargetView, _Mapping]]] = ..., nodes: _Optional[_Iterable[_Union[SignalNodeView, _Mapping]]] = ..., node_states: _Optional[_Iterable[_Union[SignalNodeStateView, _Mapping]]] = ..., labels: _Optional[_Iterable[_Union[SignalLabelView, _Mapping]]] = ..., capacity: _Optional[_Union[SignalCapacityView, _Mapping]] = ..., liveness_fault: _Optional[str] = ...) -> None: ...

class SignalNodeStateView(_message.Message):
    __slots__ = ("node", "state", "state_text")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        LIVE: _ClassVar[SignalNodeStateView.State]
        SWITCHED_OFF: _ClassVar[SignalNodeStateView.State]
        LEFT_OUT: _ClassVar[SignalNodeStateView.State]
    LIVE: SignalNodeStateView.State
    SWITCHED_OFF: SignalNodeStateView.State
    LEFT_OUT: SignalNodeStateView.State
    NODE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    node: str
    state: SignalNodeStateView.State
    state_text: str
    def __init__(self, node: _Optional[str] = ..., state: _Optional[_Union[SignalNodeStateView.State, str]] = ..., state_text: _Optional[str] = ...) -> None: ...

class SignalLabelView(_message.Message):
    __slots__ = ("name", "writer_node", "on_fallback", "is_live", "value", "unit", "writer_nodes", "reader_nodes", "state_text", "fallback")
    NAME_FIELD_NUMBER: _ClassVar[int]
    WRITER_NODE_FIELD_NUMBER: _ClassVar[int]
    ON_FALLBACK_FIELD_NUMBER: _ClassVar[int]
    IS_LIVE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    WRITER_NODES_FIELD_NUMBER: _ClassVar[int]
    READER_NODES_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FALLBACK_FIELD_NUMBER: _ClassVar[int]
    name: str
    writer_node: str
    on_fallback: bool
    is_live: bool
    value: float
    unit: str
    writer_nodes: _containers.RepeatedScalarFieldContainer[str]
    reader_nodes: _containers.RepeatedScalarFieldContainer[str]
    state_text: str
    fallback: float
    def __init__(self, name: _Optional[str] = ..., writer_node: _Optional[str] = ..., on_fallback: _Optional[bool] = ..., is_live: _Optional[bool] = ..., value: _Optional[float] = ..., unit: _Optional[str] = ..., writer_nodes: _Optional[_Iterable[str]] = ..., reader_nodes: _Optional[_Iterable[str]] = ..., state_text: _Optional[str] = ..., fallback: _Optional[float] = ...) -> None: ...

class SignalCapacityView(_message.Message):
    __slots__ = ("nodes_used", "nodes_max", "models_used", "models_max", "linear_used", "linear_max", "probes_used", "probes_max", "text")
    NODES_USED_FIELD_NUMBER: _ClassVar[int]
    NODES_MAX_FIELD_NUMBER: _ClassVar[int]
    MODELS_USED_FIELD_NUMBER: _ClassVar[int]
    MODELS_MAX_FIELD_NUMBER: _ClassVar[int]
    LINEAR_USED_FIELD_NUMBER: _ClassVar[int]
    LINEAR_MAX_FIELD_NUMBER: _ClassVar[int]
    PROBES_USED_FIELD_NUMBER: _ClassVar[int]
    PROBES_MAX_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    nodes_used: int
    nodes_max: int
    models_used: int
    models_max: int
    linear_used: int
    linear_max: int
    probes_used: int
    probes_max: int
    text: str
    def __init__(self, nodes_used: _Optional[int] = ..., nodes_max: _Optional[int] = ..., models_used: _Optional[int] = ..., models_max: _Optional[int] = ..., linear_used: _Optional[int] = ..., linear_max: _Optional[int] = ..., probes_used: _Optional[int] = ..., probes_max: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class PinTargetView(_message.Message):
    __slots__ = ("pin_id", "pin_name", "node", "output", "high", "value_text", "edges", "fault_text", "resolution_text", "check_text", "level_text", "open_drain", "pull_text")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    PIN_NAME_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    CHECK_TEXT_FIELD_NUMBER: _ClassVar[int]
    LEVEL_TEXT_FIELD_NUMBER: _ClassVar[int]
    OPEN_DRAIN_FIELD_NUMBER: _ClassVar[int]
    PULL_TEXT_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    pin_name: str
    node: str
    output: int
    high: bool
    value_text: str
    edges: int
    fault_text: str
    resolution_text: str
    check_text: str
    level_text: str
    open_drain: bool
    pull_text: str
    def __init__(self, pin_id: _Optional[int] = ..., pin_name: _Optional[str] = ..., node: _Optional[str] = ..., output: _Optional[int] = ..., high: _Optional[bool] = ..., value_text: _Optional[str] = ..., edges: _Optional[int] = ..., fault_text: _Optional[str] = ..., resolution_text: _Optional[str] = ..., check_text: _Optional[str] = ..., level_text: _Optional[str] = ..., open_drain: _Optional[bool] = ..., pull_text: _Optional[str] = ...) -> None: ...

class SignalNodeView(_message.Message):
    __slots__ = ("node", "summary_text", "value_text", "hover_lines", "passing_port", "value", "samples", "sampled_us", "fault_text", "resolution_text", "sampled_by_text")
    NODE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_LINES_FIELD_NUMBER: _ClassVar[int]
    PASSING_PORT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SAMPLES_FIELD_NUMBER: _ClassVar[int]
    SAMPLED_US_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    SAMPLED_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    node: str
    summary_text: str
    value_text: str
    hover_lines: _containers.RepeatedScalarFieldContainer[str]
    passing_port: str
    value: float
    samples: int
    sampled_us: int
    fault_text: str
    resolution_text: str
    sampled_by_text: str
    def __init__(self, node: _Optional[str] = ..., summary_text: _Optional[str] = ..., value_text: _Optional[str] = ..., hover_lines: _Optional[_Iterable[str]] = ..., passing_port: _Optional[str] = ..., value: _Optional[float] = ..., samples: _Optional[int] = ..., sampled_us: _Optional[int] = ..., fault_text: _Optional[str] = ..., resolution_text: _Optional[str] = ..., sampled_by_text: _Optional[str] = ...) -> None: ...

class GraphValueRequest(_message.Message):
    __slots__ = ("node", "value", "when")
    NODE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    node: str
    value: float
    when: When
    def __init__(self, node: _Optional[str] = ..., value: _Optional[float] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class GraphValueView(_message.Message):
    __slots__ = ("node", "value", "unit", "lowest", "highest", "feeds_text", "last_writer_text", "last_written_us", "last_writer_node_key", "state_text")
    NODE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    FEEDS_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITTEN_US_FIELD_NUMBER: _ClassVar[int]
    LAST_WRITER_NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    node: str
    value: float
    unit: str
    lowest: float
    highest: float
    feeds_text: str
    last_writer_text: str
    last_written_us: int
    last_writer_node_key: str
    state_text: str
    def __init__(self, node: _Optional[str] = ..., value: _Optional[float] = ..., unit: _Optional[str] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ..., feeds_text: _Optional[str] = ..., last_writer_text: _Optional[str] = ..., last_written_us: _Optional[int] = ..., last_writer_node_key: _Optional[str] = ..., state_text: _Optional[str] = ...) -> None: ...

class ProbeView(_message.Message):
    __slots__ = ("name", "channel_id", "node", "output", "is_live", "last_value", "last_value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    IS_LIVE_FIELD_NUMBER: _ClassVar[int]
    LAST_VALUE_FIELD_NUMBER: _ClassVar[int]
    LAST_VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    channel_id: int
    node: str
    output: int
    is_live: bool
    last_value: float
    last_value_text: str
    def __init__(self, name: _Optional[str] = ..., channel_id: _Optional[int] = ..., node: _Optional[str] = ..., output: _Optional[int] = ..., is_live: _Optional[bool] = ..., last_value: _Optional[float] = ..., last_value_text: _Optional[str] = ...) -> None: ...

class ModelList(_message.Message):
    __slots__ = ("models", "unavailable_reason")
    MODELS_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    models: _containers.RepeatedCompositeFieldContainer[ModelView]
    unavailable_reason: str
    def __init__(self, models: _Optional[_Iterable[_Union[ModelView, _Mapping]]] = ..., unavailable_reason: _Optional[str] = ...) -> None: ...

class SignalPinTargetRequest(_message.Message):
    __slots__ = ("pin_id", "node", "output", "open_drain", "pull")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    OPEN_DRAIN_FIELD_NUMBER: _ClassVar[int]
    PULL_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    node: str
    output: int
    open_drain: bool
    pull: PinPull
    def __init__(self, pin_id: _Optional[int] = ..., node: _Optional[str] = ..., output: _Optional[int] = ..., open_drain: _Optional[bool] = ..., pull: _Optional[_Union[PinPull, str]] = ...) -> None: ...

class SignalTargetRequest(_message.Message):
    __slots__ = ("channel_id", "node", "output")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    node: str
    output: int
    def __init__(self, channel_id: _Optional[int] = ..., node: _Optional[str] = ..., output: _Optional[int] = ...) -> None: ...

class SignalProbeRequest(_message.Message):
    __slots__ = ("name", "node", "output", "sample_us")
    NAME_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_US_FIELD_NUMBER: _ClassVar[int]
    name: str
    node: str
    output: int
    sample_us: int
    def __init__(self, name: _Optional[str] = ..., node: _Optional[str] = ..., output: _Optional[int] = ..., sample_us: _Optional[int] = ...) -> None: ...

class SignalGraphRequest(_message.Message):
    __slots__ = ("nodes", "targets", "probes", "event_links", "groups", "pin_targets", "labels", "when")
    NODES_FIELD_NUMBER: _ClassVar[int]
    TARGETS_FIELD_NUMBER: _ClassVar[int]
    PROBES_FIELD_NUMBER: _ClassVar[int]
    EVENT_LINKS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    PIN_TARGETS_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[SignalNodeRequest]
    targets: _containers.RepeatedCompositeFieldContainer[SignalTargetRequest]
    probes: _containers.RepeatedCompositeFieldContainer[SignalProbeRequest]
    event_links: _containers.RepeatedCompositeFieldContainer[EventLinkRequest]
    groups: _containers.RepeatedCompositeFieldContainer[ChainGroupRequest]
    pin_targets: _containers.RepeatedCompositeFieldContainer[SignalPinTargetRequest]
    labels: _containers.RepeatedCompositeFieldContainer[SignalLabelRequest]
    when: When
    def __init__(self, nodes: _Optional[_Iterable[_Union[SignalNodeRequest, _Mapping]]] = ..., targets: _Optional[_Iterable[_Union[SignalTargetRequest, _Mapping]]] = ..., probes: _Optional[_Iterable[_Union[SignalProbeRequest, _Mapping]]] = ..., event_links: _Optional[_Iterable[_Union[EventLinkRequest, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[ChainGroupRequest, _Mapping]]] = ..., pin_targets: _Optional[_Iterable[_Union[SignalPinTargetRequest, _Mapping]]] = ..., labels: _Optional[_Iterable[_Union[SignalLabelRequest, _Mapping]]] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class WaveformList(_message.Message):
    __slots__ = ("waveforms",)
    WAVEFORMS_FIELD_NUMBER: _ClassVar[int]
    waveforms: _containers.RepeatedCompositeFieldContainer[WaveformView]
    def __init__(self, waveforms: _Optional[_Iterable[_Union[WaveformView, _Mapping]]] = ...) -> None: ...

class VariableView(_message.Message):
    __slots__ = ("variable_id", "path", "name", "root", "segments", "encoding", "byte_width", "link_time_address", "runtime_address", "is_writable", "bit_offset", "bit_width", "origin", "is_firmware", "declared_in", "display_type", "display_address", "is_enum", "enumerators", "target_address", "display_target_address", "target_region", "declared_line")
    VARIABLE_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROOT_FIELD_NUMBER: _ClassVar[int]
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    ENCODING_FIELD_NUMBER: _ClassVar[int]
    BYTE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    LINK_TIME_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IS_WRITABLE_FIELD_NUMBER: _ClassVar[int]
    BIT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    BIT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    IS_FIRMWARE_FIELD_NUMBER: _ClassVar[int]
    DECLARED_IN_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_TYPE_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IS_ENUM_FIELD_NUMBER: _ClassVar[int]
    ENUMERATORS_FIELD_NUMBER: _ClassVar[int]
    TARGET_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_TARGET_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TARGET_REGION_FIELD_NUMBER: _ClassVar[int]
    DECLARED_LINE_FIELD_NUMBER: _ClassVar[int]
    variable_id: int
    path: str
    name: str
    root: str
    segments: _containers.RepeatedScalarFieldContainer[str]
    encoding: str
    byte_width: int
    link_time_address: int
    runtime_address: int
    is_writable: bool
    bit_offset: int
    bit_width: int
    origin: str
    is_firmware: bool
    declared_in: str
    display_type: str
    display_address: str
    is_enum: bool
    enumerators: _containers.RepeatedCompositeFieldContainer[Enumerator]
    target_address: int
    display_target_address: str
    target_region: str
    declared_line: int
    def __init__(self, variable_id: _Optional[int] = ..., path: _Optional[str] = ..., name: _Optional[str] = ..., root: _Optional[str] = ..., segments: _Optional[_Iterable[str]] = ..., encoding: _Optional[str] = ..., byte_width: _Optional[int] = ..., link_time_address: _Optional[int] = ..., runtime_address: _Optional[int] = ..., is_writable: _Optional[bool] = ..., bit_offset: _Optional[int] = ..., bit_width: _Optional[int] = ..., origin: _Optional[str] = ..., is_firmware: _Optional[bool] = ..., declared_in: _Optional[str] = ..., display_type: _Optional[str] = ..., display_address: _Optional[str] = ..., is_enum: _Optional[bool] = ..., enumerators: _Optional[_Iterable[_Union[Enumerator, _Mapping]]] = ..., target_address: _Optional[int] = ..., display_target_address: _Optional[str] = ..., target_region: _Optional[str] = ..., declared_line: _Optional[int] = ...) -> None: ...

class Enumerator(_message.Message):
    __slots__ = ("value", "name")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    value: int
    name: str
    def __init__(self, value: _Optional[int] = ..., name: _Optional[str] = ...) -> None: ...

class VariableCatalogue(_message.Message):
    __slots__ = ("variables", "unavailable_reason")
    VARIABLES_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    variables: _containers.RepeatedCompositeFieldContainer[VariableView]
    unavailable_reason: str
    def __init__(self, variables: _Optional[_Iterable[_Union[VariableView, _Mapping]]] = ..., unavailable_reason: _Optional[str] = ...) -> None: ...

class Scaling(_message.Message):
    __slots__ = ("scale", "offset")
    SCALE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    scale: float
    offset: float
    def __init__(self, scale: _Optional[float] = ..., offset: _Optional[float] = ...) -> None: ...

class VariableChoice(_message.Message):
    __slots__ = ("variable_id", "scaling", "format")
    VARIABLE_ID_FIELD_NUMBER: _ClassVar[int]
    SCALING_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    variable_id: int
    scaling: Scaling
    format: WatchFormat
    def __init__(self, variable_id: _Optional[int] = ..., scaling: _Optional[_Union[Scaling, _Mapping]] = ..., format: _Optional[_Union[WatchFormat, str]] = ...) -> None: ...

class WatchView(_message.Message):
    __slots__ = ("channel_id", "path", "name", "encoding", "byte_width", "runtime_address", "is_writable", "value", "bit_offset", "bit_width", "display_value", "range_text", "lowest", "highest", "resolution", "raw_value", "scaling", "read_period_us", "read_period_text", "enumerators", "value_name", "resting", "resting_text", "image", "format", "formats", "format_note", "write_text")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENCODING_FIELD_NUMBER: _ClassVar[int]
    BYTE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    IS_WRITABLE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    BIT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    BIT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_VALUE_FIELD_NUMBER: _ClassVar[int]
    RANGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    RAW_VALUE_FIELD_NUMBER: _ClassVar[int]
    SCALING_FIELD_NUMBER: _ClassVar[int]
    READ_PERIOD_US_FIELD_NUMBER: _ClassVar[int]
    READ_PERIOD_TEXT_FIELD_NUMBER: _ClassVar[int]
    ENUMERATORS_FIELD_NUMBER: _ClassVar[int]
    VALUE_NAME_FIELD_NUMBER: _ClassVar[int]
    RESTING_FIELD_NUMBER: _ClassVar[int]
    RESTING_TEXT_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    FORMATS_FIELD_NUMBER: _ClassVar[int]
    FORMAT_NOTE_FIELD_NUMBER: _ClassVar[int]
    WRITE_TEXT_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    path: str
    name: str
    encoding: str
    byte_width: int
    runtime_address: int
    is_writable: bool
    value: float
    bit_offset: int
    bit_width: int
    display_value: str
    range_text: str
    lowest: float
    highest: float
    resolution: float
    raw_value: float
    scaling: Scaling
    read_period_us: int
    read_period_text: str
    enumerators: _containers.RepeatedCompositeFieldContainer[Enumerator]
    value_name: str
    resting: bool
    resting_text: str
    image: str
    format: WatchFormat
    formats: _containers.RepeatedScalarFieldContainer[WatchFormat]
    format_note: str
    write_text: str
    def __init__(self, channel_id: _Optional[int] = ..., path: _Optional[str] = ..., name: _Optional[str] = ..., encoding: _Optional[str] = ..., byte_width: _Optional[int] = ..., runtime_address: _Optional[int] = ..., is_writable: _Optional[bool] = ..., value: _Optional[float] = ..., bit_offset: _Optional[int] = ..., bit_width: _Optional[int] = ..., display_value: _Optional[str] = ..., range_text: _Optional[str] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ..., resolution: _Optional[float] = ..., raw_value: _Optional[float] = ..., scaling: _Optional[_Union[Scaling, _Mapping]] = ..., read_period_us: _Optional[int] = ..., read_period_text: _Optional[str] = ..., enumerators: _Optional[_Iterable[_Union[Enumerator, _Mapping]]] = ..., value_name: _Optional[str] = ..., resting: _Optional[bool] = ..., resting_text: _Optional[str] = ..., image: _Optional[str] = ..., format: _Optional[_Union[WatchFormat, str]] = ..., formats: _Optional[_Iterable[_Union[WatchFormat, str]]] = ..., format_note: _Optional[str] = ..., write_text: _Optional[str] = ...) -> None: ...

class WatchFormatChoice(_message.Message):
    __slots__ = ("channel_id", "format")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    format: WatchFormat
    def __init__(self, channel_id: _Optional[int] = ..., format: _Optional[_Union[WatchFormat, str]] = ...) -> None: ...

class WatchList(_message.Message):
    __slots__ = ("watches",)
    WATCHES_FIELD_NUMBER: _ClassVar[int]
    watches: _containers.RepeatedCompositeFieldContainer[WatchView]
    def __init__(self, watches: _Optional[_Iterable[_Union[WatchView, _Mapping]]] = ...) -> None: ...

class WatchChoice(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    def __init__(self, channel_id: _Optional[int] = ...) -> None: ...

class VariableWrite(_message.Message):
    __slots__ = ("channel_id", "value", "when")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    channel_id: int
    value: float
    when: When
    def __init__(self, channel_id: _Optional[int] = ..., value: _Optional[float] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class BusList(_message.Message):
    __slots__ = ("buses",)
    BUSES_FIELD_NUMBER: _ClassVar[int]
    buses: _containers.RepeatedCompositeFieldContainer[BusView]
    def __init__(self, buses: _Optional[_Iterable[_Union[BusView, _Mapping]]] = ...) -> None: ...

class ComponentView(_message.Message):
    __slots__ = ("bus_id", "address", "name", "model", "properties", "address_value")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_VALUE_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    address: str
    name: str
    model: str
    properties: _containers.RepeatedScalarFieldContainer[int]
    address_value: int
    def __init__(self, bus_id: _Optional[int] = ..., address: _Optional[str] = ..., name: _Optional[str] = ..., model: _Optional[str] = ..., properties: _Optional[_Iterable[int]] = ..., address_value: _Optional[int] = ...) -> None: ...

class ComponentList(_message.Message):
    __slots__ = ("components",)
    COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    components: _containers.RepeatedCompositeFieldContainer[ComponentView]
    def __init__(self, components: _Optional[_Iterable[_Union[ComponentView, _Mapping]]] = ...) -> None: ...

class PartyView(_message.Message):
    __slots__ = ("address", "name", "is_silent")
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    IS_SILENT_FIELD_NUMBER: _ClassVar[int]
    address: str
    name: str
    is_silent: bool
    def __init__(self, address: _Optional[str] = ..., name: _Optional[str] = ..., is_silent: _Optional[bool] = ...) -> None: ...

class StepView(_message.Message):
    __slots__ = ("sim_us", "gap", "column", "is_outbound", "payload", "response", "was_taken")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    GAP_FIELD_NUMBER: _ClassVar[int]
    COLUMN_FIELD_NUMBER: _ClassVar[int]
    IS_OUTBOUND_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    WAS_TAKEN_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    gap: str
    column: int
    is_outbound: bool
    payload: str
    response: str
    was_taken: bool
    def __init__(self, sim_us: _Optional[int] = ..., gap: _Optional[str] = ..., column: _Optional[int] = ..., is_outbound: _Optional[bool] = ..., payload: _Optional[str] = ..., response: _Optional[str] = ..., was_taken: _Optional[bool] = ...) -> None: ...

class LadderView(_message.Message):
    __slots__ = ("bus_name", "parties", "steps", "note", "position")
    BUS_NAME_FIELD_NUMBER: _ClassVar[int]
    PARTIES_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    bus_name: str
    parties: _containers.RepeatedCompositeFieldContainer[PartyView]
    steps: _containers.RepeatedCompositeFieldContainer[StepView]
    note: str
    position: ViewPosition
    def __init__(self, bus_name: _Optional[str] = ..., parties: _Optional[_Iterable[_Union[PartyView, _Mapping]]] = ..., steps: _Optional[_Iterable[_Union[StepView, _Mapping]]] = ..., note: _Optional[str] = ..., position: _Optional[_Union[ViewPosition, _Mapping]] = ...) -> None: ...

class LadderChoice(_message.Message):
    __slots__ = ("bus_id",)
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    def __init__(self, bus_id: _Optional[int] = ...) -> None: ...

class WindowView(_message.Message):
    __slots__ = ("start_us", "end_us")
    START_US_FIELD_NUMBER: _ClassVar[int]
    END_US_FIELD_NUMBER: _ClassVar[int]
    start_us: int
    end_us: int
    def __init__(self, start_us: _Optional[int] = ..., end_us: _Optional[int] = ...) -> None: ...

class MarkView(_message.Message):
    __slots__ = ("sim_us", "label", "detail", "duration_us", "is_doubtful", "is_high")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    IS_DOUBTFUL_FIELD_NUMBER: _ClassVar[int]
    IS_HIGH_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    label: str
    detail: str
    duration_us: int
    is_doubtful: bool
    is_high: bool
    def __init__(self, sim_us: _Optional[int] = ..., label: _Optional[str] = ..., detail: _Optional[str] = ..., duration_us: _Optional[int] = ..., is_doubtful: _Optional[bool] = ..., is_high: _Optional[bool] = ...) -> None: ...

class LaneView(_message.Message):
    __slots__ = ("key", "label", "kind", "marks", "count", "gaps", "usual_gap_us", "worst_gap_us", "summary")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    MARKS_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    GAPS_FIELD_NUMBER: _ClassVar[int]
    USUAL_GAP_US_FIELD_NUMBER: _ClassVar[int]
    WORST_GAP_US_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    kind: str
    marks: _containers.RepeatedCompositeFieldContainer[MarkView]
    count: int
    gaps: _containers.RepeatedCompositeFieldContainer[GapPoint]
    usual_gap_us: int
    worst_gap_us: int
    summary: str
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., kind: _Optional[str] = ..., marks: _Optional[_Iterable[_Union[MarkView, _Mapping]]] = ..., count: _Optional[int] = ..., gaps: _Optional[_Iterable[_Union[GapPoint, _Mapping]]] = ..., usual_gap_us: _Optional[int] = ..., worst_gap_us: _Optional[int] = ..., summary: _Optional[str] = ...) -> None: ...

class CurveView(_message.Message):
    __slots__ = ("key", "label", "channel_id", "points", "lowest", "highest")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    channel_id: int
    points: _containers.RepeatedCompositeFieldContainer[CurvePoint]
    lowest: float
    highest: float
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., channel_id: _Optional[int] = ..., points: _Optional[_Iterable[_Union[CurvePoint, _Mapping]]] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ...) -> None: ...

class TimelineView(_message.Message):
    __slots__ = ("window", "recorded", "curves", "lanes", "is_empty", "position")
    WINDOW_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FIELD_NUMBER: _ClassVar[int]
    CURVES_FIELD_NUMBER: _ClassVar[int]
    LANES_FIELD_NUMBER: _ClassVar[int]
    IS_EMPTY_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    window: WindowView
    recorded: WindowView
    curves: _containers.RepeatedCompositeFieldContainer[CurveView]
    lanes: _containers.RepeatedCompositeFieldContainer[LaneView]
    is_empty: bool
    position: ViewPosition
    def __init__(self, window: _Optional[_Union[WindowView, _Mapping]] = ..., recorded: _Optional[_Union[WindowView, _Mapping]] = ..., curves: _Optional[_Iterable[_Union[CurveView, _Mapping]]] = ..., lanes: _Optional[_Iterable[_Union[LaneView, _Mapping]]] = ..., is_empty: _Optional[bool] = ..., position: _Optional[_Union[ViewPosition, _Mapping]] = ...) -> None: ...

class Following(_message.Message):
    __slots__ = ("wanted",)
    WANTED_FIELD_NUMBER: _ClassVar[int]
    wanted: bool
    def __init__(self, wanted: _Optional[bool] = ...) -> None: ...

class TimelineRequest(_message.Message):
    __slots__ = ("window_us",)
    WINDOW_US_FIELD_NUMBER: _ClassVar[int]
    window_us: int
    def __init__(self, window_us: _Optional[int] = ...) -> None: ...

class CallTimingView(_message.Message):
    __slots__ = ("function", "calls", "answered_calls", "total_host_ns", "mean", "longest", "is_never_answered", "bands", "shape", "origin", "not_modelled_reason")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    ANSWERED_CALLS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_HOST_NS_FIELD_NUMBER: _ClassVar[int]
    MEAN_FIELD_NUMBER: _ClassVar[int]
    LONGEST_FIELD_NUMBER: _ClassVar[int]
    IS_NEVER_ANSWERED_FIELD_NUMBER: _ClassVar[int]
    BANDS_FIELD_NUMBER: _ClassVar[int]
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    NOT_MODELLED_REASON_FIELD_NUMBER: _ClassVar[int]
    function: str
    calls: int
    answered_calls: int
    total_host_ns: int
    mean: str
    longest: str
    is_never_answered: bool
    bands: _containers.RepeatedScalarFieldContainer[int]
    shape: str
    origin: str
    not_modelled_reason: str
    def __init__(self, function: _Optional[str] = ..., calls: _Optional[int] = ..., answered_calls: _Optional[int] = ..., total_host_ns: _Optional[int] = ..., mean: _Optional[str] = ..., longest: _Optional[str] = ..., is_never_answered: _Optional[bool] = ..., bands: _Optional[_Iterable[int]] = ..., shape: _Optional[str] = ..., origin: _Optional[str] = ..., not_modelled_reason: _Optional[str] = ...) -> None: ...

class TimingReportView(_message.Message):
    __slots__ = ("entries", "heaviest_host_ns")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    HEAVIEST_HOST_NS_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CallTimingView]
    heaviest_host_ns: int
    def __init__(self, entries: _Optional[_Iterable[_Union[CallTimingView, _Mapping]]] = ..., heaviest_host_ns: _Optional[int] = ...) -> None: ...

class ProfileEntryView(_message.Message):
    __slots__ = ("name", "origin", "directory", "file_name", "calls", "self_nanoseconds", "total_nanoseconds", "self_text", "total_text", "mean_text", "longest_text", "source_path", "line")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    DIRECTORY_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    SELF_NANOSECONDS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_NANOSECONDS_FIELD_NUMBER: _ClassVar[int]
    SELF_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    MEAN_TEXT_FIELD_NUMBER: _ClassVar[int]
    LONGEST_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    name: str
    origin: str
    directory: str
    file_name: str
    calls: int
    self_nanoseconds: int
    total_nanoseconds: int
    self_text: str
    total_text: str
    mean_text: str
    longest_text: str
    source_path: str
    line: int
    def __init__(self, name: _Optional[str] = ..., origin: _Optional[str] = ..., directory: _Optional[str] = ..., file_name: _Optional[str] = ..., calls: _Optional[int] = ..., self_nanoseconds: _Optional[int] = ..., total_nanoseconds: _Optional[int] = ..., self_text: _Optional[str] = ..., total_text: _Optional[str] = ..., mean_text: _Optional[str] = ..., longest_text: _Optional[str] = ..., source_path: _Optional[str] = ..., line: _Optional[int] = ...) -> None: ...

class ProfileGroupView(_message.Message):
    __slots__ = ("label", "calls", "self_nanoseconds", "self_text", "share", "share_text", "children", "entry")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    SELF_NANOSECONDS_FIELD_NUMBER: _ClassVar[int]
    SELF_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHARE_FIELD_NUMBER: _ClassVar[int]
    SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    CHILDREN_FIELD_NUMBER: _ClassVar[int]
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    label: str
    calls: int
    self_nanoseconds: int
    self_text: str
    share: float
    share_text: str
    children: _containers.RepeatedCompositeFieldContainer[ProfileGroupView]
    entry: ProfileEntryView
    def __init__(self, label: _Optional[str] = ..., calls: _Optional[int] = ..., self_nanoseconds: _Optional[int] = ..., self_text: _Optional[str] = ..., share: _Optional[float] = ..., share_text: _Optional[str] = ..., children: _Optional[_Iterable[_Union[ProfileGroupView, _Mapping]]] = ..., entry: _Optional[_Union[ProfileEntryView, _Mapping]] = ...) -> None: ...

class ProfileView(_message.Message):
    __slots__ = ("groups", "heaviest", "measured_nanoseconds", "measured_text", "lost_functions", "is_profiling", "note", "life")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    HEAVIEST_FIELD_NUMBER: _ClassVar[int]
    MEASURED_NANOSECONDS_FIELD_NUMBER: _ClassVar[int]
    MEASURED_TEXT_FIELD_NUMBER: _ClassVar[int]
    LOST_FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    IS_PROFILING_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[ProfileGroupView]
    heaviest: _containers.RepeatedCompositeFieldContainer[ProfileEntryView]
    measured_nanoseconds: int
    measured_text: str
    lost_functions: int
    is_profiling: bool
    note: str
    life: int
    def __init__(self, groups: _Optional[_Iterable[_Union[ProfileGroupView, _Mapping]]] = ..., heaviest: _Optional[_Iterable[_Union[ProfileEntryView, _Mapping]]] = ..., measured_nanoseconds: _Optional[int] = ..., measured_text: _Optional[str] = ..., lost_functions: _Optional[int] = ..., is_profiling: _Optional[bool] = ..., note: _Optional[str] = ..., life: _Optional[int] = ...) -> None: ...

class FrameView(_message.Message):
    __slots__ = ("name", "origin", "depth", "start", "width", "calls", "total", "own", "share", "caption")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    OWN_FIELD_NUMBER: _ClassVar[int]
    SHARE_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    name: str
    origin: str
    depth: int
    start: float
    width: float
    calls: int
    total: str
    own: str
    share: float
    caption: str
    def __init__(self, name: _Optional[str] = ..., origin: _Optional[str] = ..., depth: _Optional[int] = ..., start: _Optional[float] = ..., width: _Optional[float] = ..., calls: _Optional[int] = ..., total: _Optional[str] = ..., own: _Optional[str] = ..., share: _Optional[float] = ..., caption: _Optional[str] = ...) -> None: ...

class FlameView(_message.Message):
    __slots__ = ("frames", "depth", "total", "note", "is_watched")
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    IS_WATCHED_FIELD_NUMBER: _ClassVar[int]
    frames: _containers.RepeatedCompositeFieldContainer[FrameView]
    depth: int
    total: str
    note: str
    is_watched: bool
    def __init__(self, frames: _Optional[_Iterable[_Union[FrameView, _Mapping]]] = ..., depth: _Optional[int] = ..., total: _Optional[str] = ..., note: _Optional[str] = ..., is_watched: _Optional[bool] = ...) -> None: ...

class StaticObjectView(_message.Message):
    __slots__ = ("name", "origin", "directory", "file_name", "bytes_used", "size_text", "is_constant")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    DIRECTORY_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    BYTES_USED_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_CONSTANT_FIELD_NUMBER: _ClassVar[int]
    name: str
    origin: str
    directory: str
    file_name: str
    bytes_used: int
    size_text: str
    is_constant: bool
    def __init__(self, name: _Optional[str] = ..., origin: _Optional[str] = ..., directory: _Optional[str] = ..., file_name: _Optional[str] = ..., bytes_used: _Optional[int] = ..., size_text: _Optional[str] = ..., is_constant: _Optional[bool] = ...) -> None: ...

class DirectoryShare(_message.Message):
    __slots__ = ("directory", "size_text")
    DIRECTORY_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    directory: str
    size_text: str
    def __init__(self, directory: _Optional[str] = ..., size_text: _Optional[str] = ...) -> None: ...

class StaticMemoryView(_message.Message):
    __slots__ = ("biggest", "by_directory", "object_count", "total_bytes", "writable_bytes", "firmware_bytes", "budget_bytes", "is_within_budget", "total_text", "writable_text", "firmware_text", "summary")
    BIGGEST_FIELD_NUMBER: _ClassVar[int]
    BY_DIRECTORY_FIELD_NUMBER: _ClassVar[int]
    OBJECT_COUNT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    WRITABLE_BYTES_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_BYTES_FIELD_NUMBER: _ClassVar[int]
    BUDGET_BYTES_FIELD_NUMBER: _ClassVar[int]
    IS_WITHIN_BUDGET_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    WRITABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    biggest: _containers.RepeatedCompositeFieldContainer[StaticObjectView]
    by_directory: _containers.RepeatedCompositeFieldContainer[DirectoryShare]
    object_count: int
    total_bytes: int
    writable_bytes: int
    firmware_bytes: int
    budget_bytes: int
    is_within_budget: bool
    total_text: str
    writable_text: str
    firmware_text: str
    summary: str
    def __init__(self, biggest: _Optional[_Iterable[_Union[StaticObjectView, _Mapping]]] = ..., by_directory: _Optional[_Iterable[_Union[DirectoryShare, _Mapping]]] = ..., object_count: _Optional[int] = ..., total_bytes: _Optional[int] = ..., writable_bytes: _Optional[int] = ..., firmware_bytes: _Optional[int] = ..., budget_bytes: _Optional[int] = ..., is_within_budget: _Optional[bool] = ..., total_text: _Optional[str] = ..., writable_text: _Optional[str] = ..., firmware_text: _Optional[str] = ..., summary: _Optional[str] = ...) -> None: ...

class StackFrameView(_message.Message):
    __slots__ = ("function", "origin", "file_name", "bytes_used", "size_text")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    BYTES_USED_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    function: str
    origin: str
    file_name: str
    bytes_used: int
    size_text: str
    def __init__(self, function: _Optional[str] = ..., origin: _Optional[str] = ..., file_name: _Optional[str] = ..., bytes_used: _Optional[int] = ..., size_text: _Optional[str] = ...) -> None: ...

class StackUsageView(_message.Message):
    __slots__ = ("path", "largest", "deepest_bytes", "deepest_depth", "deepest_text", "path_is_complete", "is_measured", "summary")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LARGEST_FIELD_NUMBER: _ClassVar[int]
    DEEPEST_BYTES_FIELD_NUMBER: _ClassVar[int]
    DEEPEST_DEPTH_FIELD_NUMBER: _ClassVar[int]
    DEEPEST_TEXT_FIELD_NUMBER: _ClassVar[int]
    PATH_IS_COMPLETE_FIELD_NUMBER: _ClassVar[int]
    IS_MEASURED_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    path: _containers.RepeatedCompositeFieldContainer[StackFrameView]
    largest: _containers.RepeatedCompositeFieldContainer[StackFrameView]
    deepest_bytes: int
    deepest_depth: int
    deepest_text: str
    path_is_complete: bool
    is_measured: bool
    summary: str
    def __init__(self, path: _Optional[_Iterable[_Union[StackFrameView, _Mapping]]] = ..., largest: _Optional[_Iterable[_Union[StackFrameView, _Mapping]]] = ..., deepest_bytes: _Optional[int] = ..., deepest_depth: _Optional[int] = ..., deepest_text: _Optional[str] = ..., path_is_complete: _Optional[bool] = ..., is_measured: _Optional[bool] = ..., summary: _Optional[str] = ...) -> None: ...

class AllocationSiteView(_message.Message):
    __slots__ = ("function", "origin", "file_name", "blocks", "bytes_used", "size_text")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    BYTES_USED_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    function: str
    origin: str
    file_name: str
    blocks: int
    bytes_used: int
    size_text: str
    def __init__(self, function: _Optional[str] = ..., origin: _Optional[str] = ..., file_name: _Optional[str] = ..., blocks: _Optional[int] = ..., bytes_used: _Optional[int] = ..., size_text: _Optional[str] = ...) -> None: ...

class HeapUsageView(_message.Message):
    __slots__ = ("outstanding", "allocations", "frees", "failures", "live_text", "peak_text", "firmware_text", "untracked_blocks", "never_allocated", "is_watched", "summary", "live_bytes", "peak_bytes")
    OUTSTANDING_FIELD_NUMBER: _ClassVar[int]
    ALLOCATIONS_FIELD_NUMBER: _ClassVar[int]
    FREES_FIELD_NUMBER: _ClassVar[int]
    FAILURES_FIELD_NUMBER: _ClassVar[int]
    LIVE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PEAK_TEXT_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNTRACKED_BLOCKS_FIELD_NUMBER: _ClassVar[int]
    NEVER_ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    IS_WATCHED_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    LIVE_BYTES_FIELD_NUMBER: _ClassVar[int]
    PEAK_BYTES_FIELD_NUMBER: _ClassVar[int]
    outstanding: _containers.RepeatedCompositeFieldContainer[AllocationSiteView]
    allocations: int
    frees: int
    failures: int
    live_text: str
    peak_text: str
    firmware_text: str
    untracked_blocks: int
    never_allocated: bool
    is_watched: bool
    summary: str
    live_bytes: int
    peak_bytes: int
    def __init__(self, outstanding: _Optional[_Iterable[_Union[AllocationSiteView, _Mapping]]] = ..., allocations: _Optional[int] = ..., frees: _Optional[int] = ..., failures: _Optional[int] = ..., live_text: _Optional[str] = ..., peak_text: _Optional[str] = ..., firmware_text: _Optional[str] = ..., untracked_blocks: _Optional[int] = ..., never_allocated: _Optional[bool] = ..., is_watched: _Optional[bool] = ..., summary: _Optional[str] = ..., live_bytes: _Optional[int] = ..., peak_bytes: _Optional[int] = ...) -> None: ...

class MemoryView(_message.Message):
    __slots__ = ("static_memory", "stack", "heap", "life", "counted_since_text")
    STATIC_MEMORY_FIELD_NUMBER: _ClassVar[int]
    STACK_FIELD_NUMBER: _ClassVar[int]
    HEAP_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    COUNTED_SINCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    static_memory: StaticMemoryView
    stack: StackUsageView
    heap: HeapUsageView
    life: int
    counted_since_text: str
    def __init__(self, static_memory: _Optional[_Union[StaticMemoryView, _Mapping]] = ..., stack: _Optional[_Union[StackUsageView, _Mapping]] = ..., heap: _Optional[_Union[HeapUsageView, _Mapping]] = ..., life: _Optional[int] = ..., counted_since_text: _Optional[str] = ...) -> None: ...

class FootprintView(_message.Message):
    __slots__ = ("available", "unavailable_text", "elf_path", "elf_text", "source_text", "regions", "sections", "files", "symbols", "summary_text", "stack_worst_case_bytes", "stack_text")
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    ELF_PATH_FIELD_NUMBER: _ClassVar[int]
    ELF_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REGIONS_FIELD_NUMBER: _ClassVar[int]
    SECTIONS_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    SYMBOLS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    STACK_WORST_CASE_BYTES_FIELD_NUMBER: _ClassVar[int]
    STACK_TEXT_FIELD_NUMBER: _ClassVar[int]
    available: bool
    unavailable_text: str
    elf_path: str
    elf_text: str
    source_text: str
    regions: _containers.RepeatedCompositeFieldContainer[MemoryRegionView]
    sections: _containers.RepeatedCompositeFieldContainer[SectionView]
    files: _containers.RepeatedCompositeFieldContainer[FootprintFile]
    symbols: _containers.RepeatedCompositeFieldContainer[FootprintSymbol]
    summary_text: str
    stack_worst_case_bytes: int
    stack_text: str
    def __init__(self, available: _Optional[bool] = ..., unavailable_text: _Optional[str] = ..., elf_path: _Optional[str] = ..., elf_text: _Optional[str] = ..., source_text: _Optional[str] = ..., regions: _Optional[_Iterable[_Union[MemoryRegionView, _Mapping]]] = ..., sections: _Optional[_Iterable[_Union[SectionView, _Mapping]]] = ..., files: _Optional[_Iterable[_Union[FootprintFile, _Mapping]]] = ..., symbols: _Optional[_Iterable[_Union[FootprintSymbol, _Mapping]]] = ..., summary_text: _Optional[str] = ..., stack_worst_case_bytes: _Optional[int] = ..., stack_text: _Optional[str] = ...) -> None: ...

class MemoryRegionView(_message.Message):
    __slots__ = ("name", "origin", "length", "used", "used_text", "share_permille", "budget_permille", "state", "state_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    USED_FIELD_NUMBER: _ClassVar[int]
    USED_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHARE_PERMILLE_FIELD_NUMBER: _ClassVar[int]
    BUDGET_PERMILLE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    origin: int
    length: int
    used: int
    used_text: str
    share_permille: int
    budget_permille: int
    state: BudgetState
    state_text: str
    def __init__(self, name: _Optional[str] = ..., origin: _Optional[int] = ..., length: _Optional[int] = ..., used: _Optional[int] = ..., used_text: _Optional[str] = ..., share_permille: _Optional[int] = ..., budget_permille: _Optional[int] = ..., state: _Optional[_Union[BudgetState, str]] = ..., state_text: _Optional[str] = ...) -> None: ...

class SectionView(_message.Message):
    __slots__ = ("name", "kind", "region", "load_region", "address", "size", "size_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    LOAD_REGION_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: SectionKind
    region: str
    load_region: str
    address: int
    size: int
    size_text: str
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[_Union[SectionKind, str]] = ..., region: _Optional[str] = ..., load_region: _Optional[str] = ..., address: _Optional[int] = ..., size: _Optional[int] = ..., size_text: _Optional[str] = ...) -> None: ...

class FootprintFile(_message.Message):
    __slots__ = ("path", "display_path", "flash_bytes", "ram_bytes", "text", "rodata", "data", "bss", "flash_text", "ram_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_PATH_FIELD_NUMBER: _ClassVar[int]
    FLASH_BYTES_FIELD_NUMBER: _ClassVar[int]
    RAM_BYTES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    RODATA_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    BSS_FIELD_NUMBER: _ClassVar[int]
    FLASH_TEXT_FIELD_NUMBER: _ClassVar[int]
    RAM_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    display_path: str
    flash_bytes: int
    ram_bytes: int
    text: int
    rodata: int
    data: int
    bss: int
    flash_text: str
    ram_text: str
    def __init__(self, path: _Optional[str] = ..., display_path: _Optional[str] = ..., flash_bytes: _Optional[int] = ..., ram_bytes: _Optional[int] = ..., text: _Optional[int] = ..., rodata: _Optional[int] = ..., data: _Optional[int] = ..., bss: _Optional[int] = ..., flash_text: _Optional[str] = ..., ram_text: _Optional[str] = ...) -> None: ...

class FootprintSymbol(_message.Message):
    __slots__ = ("name", "file", "section", "kind", "address", "size", "size_text", "region")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    SECTION_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    name: str
    file: str
    section: str
    kind: SectionKind
    address: int
    size: int
    size_text: str
    region: str
    def __init__(self, name: _Optional[str] = ..., file: _Optional[str] = ..., section: _Optional[str] = ..., kind: _Optional[_Union[SectionKind, str]] = ..., address: _Optional[int] = ..., size: _Optional[int] = ..., size_text: _Optional[str] = ..., region: _Optional[str] = ...) -> None: ...

class BusView(_message.Message):
    __slots__ = ("bus_id", "kind", "name", "bitrate_bps", "display_bitrate", "accepts_messages", "takes_address", "address_label", "takes_extended", "max_payload_bytes", "max_address", "max_extended_address", "takes_line_ending", "supports_fd", "supports_remote", "exchange_unit", "has_time_model", "controller_latency_us", "queue_depth", "queue_unit", "wires", "wires_unavailable_reason", "framing_text", "address_names", "accepts_ethernet_frames", "link_up", "link_text", "messages_unavailable_text", "jobs_unavailable_text")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BITRATE_BPS_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_BITRATE_FIELD_NUMBER: _ClassVar[int]
    ACCEPTS_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    TAKES_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_LABEL_FIELD_NUMBER: _ClassVar[int]
    TAKES_EXTENDED_FIELD_NUMBER: _ClassVar[int]
    MAX_PAYLOAD_BYTES_FIELD_NUMBER: _ClassVar[int]
    MAX_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    MAX_EXTENDED_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TAKES_LINE_ENDING_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_FD_FIELD_NUMBER: _ClassVar[int]
    SUPPORTS_REMOTE_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_UNIT_FIELD_NUMBER: _ClassVar[int]
    HAS_TIME_MODEL_FIELD_NUMBER: _ClassVar[int]
    CONTROLLER_LATENCY_US_FIELD_NUMBER: _ClassVar[int]
    QUEUE_DEPTH_FIELD_NUMBER: _ClassVar[int]
    QUEUE_UNIT_FIELD_NUMBER: _ClassVar[int]
    WIRES_FIELD_NUMBER: _ClassVar[int]
    WIRES_UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    FRAMING_TEXT_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_NAMES_FIELD_NUMBER: _ClassVar[int]
    ACCEPTS_ETHERNET_FRAMES_FIELD_NUMBER: _ClassVar[int]
    LINK_UP_FIELD_NUMBER: _ClassVar[int]
    LINK_TEXT_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    JOBS_UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    kind: str
    name: str
    bitrate_bps: int
    display_bitrate: str
    accepts_messages: bool
    takes_address: bool
    address_label: str
    takes_extended: bool
    max_payload_bytes: int
    max_address: int
    max_extended_address: int
    takes_line_ending: bool
    supports_fd: bool
    supports_remote: bool
    exchange_unit: ExchangeUnit
    has_time_model: bool
    controller_latency_us: int
    queue_depth: int
    queue_unit: ExchangeUnit
    wires: _containers.RepeatedCompositeFieldContainer[WireDecl]
    wires_unavailable_reason: str
    framing_text: str
    address_names: _containers.RepeatedCompositeFieldContainer[AddressName]
    accepts_ethernet_frames: bool
    link_up: bool
    link_text: str
    messages_unavailable_text: str
    jobs_unavailable_text: str
    def __init__(self, bus_id: _Optional[int] = ..., kind: _Optional[str] = ..., name: _Optional[str] = ..., bitrate_bps: _Optional[int] = ..., display_bitrate: _Optional[str] = ..., accepts_messages: _Optional[bool] = ..., takes_address: _Optional[bool] = ..., address_label: _Optional[str] = ..., takes_extended: _Optional[bool] = ..., max_payload_bytes: _Optional[int] = ..., max_address: _Optional[int] = ..., max_extended_address: _Optional[int] = ..., takes_line_ending: _Optional[bool] = ..., supports_fd: _Optional[bool] = ..., supports_remote: _Optional[bool] = ..., exchange_unit: _Optional[_Union[ExchangeUnit, str]] = ..., has_time_model: _Optional[bool] = ..., controller_latency_us: _Optional[int] = ..., queue_depth: _Optional[int] = ..., queue_unit: _Optional[_Union[ExchangeUnit, str]] = ..., wires: _Optional[_Iterable[_Union[WireDecl, _Mapping]]] = ..., wires_unavailable_reason: _Optional[str] = ..., framing_text: _Optional[str] = ..., address_names: _Optional[_Iterable[_Union[AddressName, _Mapping]]] = ..., accepts_ethernet_frames: _Optional[bool] = ..., link_up: _Optional[bool] = ..., link_text: _Optional[str] = ..., messages_unavailable_text: _Optional[str] = ..., jobs_unavailable_text: _Optional[str] = ...) -> None: ...

class AddressName(_message.Message):
    __slots__ = ("value", "text")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    value: int
    text: str
    def __init__(self, value: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class WireDecl(_message.Message):
    __slots__ = ("wire_id", "name", "idle_high", "description")
    WIRE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    IDLE_HIGH_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    wire_id: int
    name: str
    idle_high: bool
    description: str
    def __init__(self, wire_id: _Optional[int] = ..., name: _Optional[str] = ..., idle_high: _Optional[bool] = ..., description: _Optional[str] = ...) -> None: ...

class WireRequest(_message.Message):
    __slots__ = ("bus_id", "wire_ids", "from_us", "to_us", "max_edges", "epoch")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    WIRE_IDS_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    MAX_EDGES_FIELD_NUMBER: _ClassVar[int]
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    wire_ids: _containers.RepeatedScalarFieldContainer[int]
    from_us: int
    to_us: int
    max_edges: int
    epoch: int
    def __init__(self, bus_id: _Optional[int] = ..., wire_ids: _Optional[_Iterable[int]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., max_edges: _Optional[int] = ..., epoch: _Optional[int] = ...) -> None: ...

class WireLevel(_message.Message):
    __slots__ = ("wire_id", "high")
    WIRE_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    wire_id: int
    high: bool
    def __init__(self, wire_id: _Optional[int] = ..., high: _Optional[bool] = ...) -> None: ...

class WireEdge(_message.Message):
    __slots__ = ("sim_us", "wire_id", "high")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    WIRE_ID_FIELD_NUMBER: _ClassVar[int]
    HIGH_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    wire_id: int
    high: bool
    def __init__(self, sim_us: _Optional[int] = ..., wire_id: _Optional[int] = ..., high: _Optional[bool] = ...) -> None: ...

class WireField(_message.Message):
    __slots__ = ("start_us", "end_us", "wire_id", "kind", "value", "text")
    START_US_FIELD_NUMBER: _ClassVar[int]
    END_US_FIELD_NUMBER: _ClassVar[int]
    WIRE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    start_us: int
    end_us: int
    wire_id: int
    kind: WireFieldKind
    value: int
    text: str
    def __init__(self, start_us: _Optional[int] = ..., end_us: _Optional[int] = ..., wire_id: _Optional[int] = ..., kind: _Optional[_Union[WireFieldKind, str]] = ..., value: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class WireReply(_message.Message):
    __slots__ = ("edges", "fields", "levels", "truncated", "truncated_at_us", "position", "from_us", "to_us", "unavailable_reason")
    EDGES_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_AT_US_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    edges: _containers.RepeatedCompositeFieldContainer[WireEdge]
    fields: _containers.RepeatedCompositeFieldContainer[WireField]
    levels: _containers.RepeatedCompositeFieldContainer[WireLevel]
    truncated: bool
    truncated_at_us: int
    position: ViewPosition
    from_us: int
    to_us: int
    unavailable_reason: str
    def __init__(self, edges: _Optional[_Iterable[_Union[WireEdge, _Mapping]]] = ..., fields: _Optional[_Iterable[_Union[WireField, _Mapping]]] = ..., levels: _Optional[_Iterable[_Union[WireLevel, _Mapping]]] = ..., truncated: _Optional[bool] = ..., truncated_at_us: _Optional[int] = ..., position: _Optional[_Union[ViewPosition, _Mapping]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., unavailable_reason: _Optional[str] = ...) -> None: ...

class SourceFileView(_message.Message):
    __slots__ = ("path", "display_path", "origin", "is_header", "is_project", "state", "state_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_PATH_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    IS_HEADER_FIELD_NUMBER: _ClassVar[int]
    IS_PROJECT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    display_path: str
    origin: str
    is_header: bool
    is_project: bool
    state: SourceState
    state_text: str
    def __init__(self, path: _Optional[str] = ..., display_path: _Optional[str] = ..., origin: _Optional[str] = ..., is_header: _Optional[bool] = ..., is_project: _Optional[bool] = ..., state: _Optional[_Union[SourceState, str]] = ..., state_text: _Optional[str] = ...) -> None: ...

class SourceTreeView(_message.Message):
    __slots__ = ("files", "note")
    FILES_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[SourceFileView]
    note: str
    def __init__(self, files: _Optional[_Iterable[_Union[SourceFileView, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class SourceRequest(_message.Message):
    __slots__ = ("path", "from_disk", "image")
    PATH_FIELD_NUMBER: _ClassVar[int]
    FROM_DISK_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    path: str
    from_disk: bool
    image: str
    def __init__(self, path: _Optional[str] = ..., from_disk: _Optional[bool] = ..., image: _Optional[str] = ...) -> None: ...

class SourceText(_message.Message):
    __slots__ = ("path", "as_built", "text", "digest", "state", "state_text", "note")
    PATH_FIELD_NUMBER: _ClassVar[int]
    AS_BUILT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DIGEST_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    path: str
    as_built: bool
    text: str
    digest: str
    state: SourceState
    state_text: str
    note: str
    def __init__(self, path: _Optional[str] = ..., as_built: _Optional[bool] = ..., text: _Optional[str] = ..., digest: _Optional[str] = ..., state: _Optional[_Union[SourceState, str]] = ..., state_text: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class SemanticSpan(_message.Message):
    __slots__ = ("line", "column", "length", "kind", "kind_text", "name", "caption", "declared_path", "declared_line")
    LINE_FIELD_NUMBER: _ClassVar[int]
    COLUMN_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    DECLARED_PATH_FIELD_NUMBER: _ClassVar[int]
    DECLARED_LINE_FIELD_NUMBER: _ClassVar[int]
    line: int
    column: int
    length: int
    kind: SymbolKind
    kind_text: str
    name: str
    caption: str
    declared_path: str
    declared_line: int
    def __init__(self, line: _Optional[int] = ..., column: _Optional[int] = ..., length: _Optional[int] = ..., kind: _Optional[_Union[SymbolKind, str]] = ..., kind_text: _Optional[str] = ..., name: _Optional[str] = ..., caption: _Optional[str] = ..., declared_path: _Optional[str] = ..., declared_line: _Optional[int] = ...) -> None: ...

class FunctionExtentView(_message.Message):
    __slots__ = ("name", "signature", "first_line", "last_line")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    FIRST_LINE_FIELD_NUMBER: _ClassVar[int]
    LAST_LINE_FIELD_NUMBER: _ClassVar[int]
    name: str
    signature: str
    first_line: int
    last_line: int
    def __init__(self, name: _Optional[str] = ..., signature: _Optional[str] = ..., first_line: _Optional[int] = ..., last_line: _Optional[int] = ...) -> None: ...

class LineRange(_message.Message):
    __slots__ = ("first_line", "last_line")
    FIRST_LINE_FIELD_NUMBER: _ClassVar[int]
    LAST_LINE_FIELD_NUMBER: _ClassVar[int]
    first_line: int
    last_line: int
    def __init__(self, first_line: _Optional[int] = ..., last_line: _Optional[int] = ...) -> None: ...

class SemanticsView(_message.Message):
    __slots__ = ("path", "digest", "spans", "functions", "inactive", "note")
    PATH_FIELD_NUMBER: _ClassVar[int]
    DIGEST_FIELD_NUMBER: _ClassVar[int]
    SPANS_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    path: str
    digest: str
    spans: _containers.RepeatedCompositeFieldContainer[SemanticSpan]
    functions: _containers.RepeatedCompositeFieldContainer[FunctionExtentView]
    inactive: _containers.RepeatedCompositeFieldContainer[LineRange]
    note: str
    def __init__(self, path: _Optional[str] = ..., digest: _Optional[str] = ..., spans: _Optional[_Iterable[_Union[SemanticSpan, _Mapping]]] = ..., functions: _Optional[_Iterable[_Union[FunctionExtentView, _Mapping]]] = ..., inactive: _Optional[_Iterable[_Union[LineRange, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class LineCountEntry(_message.Message):
    __slots__ = ("line", "count", "count_text", "heat", "branches", "branches_taken", "partly_run", "recent", "rate_text", "rate_heat", "group_first", "group_last")
    LINE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    COUNT_TEXT_FIELD_NUMBER: _ClassVar[int]
    HEAT_FIELD_NUMBER: _ClassVar[int]
    BRANCHES_FIELD_NUMBER: _ClassVar[int]
    BRANCHES_TAKEN_FIELD_NUMBER: _ClassVar[int]
    PARTLY_RUN_FIELD_NUMBER: _ClassVar[int]
    RECENT_FIELD_NUMBER: _ClassVar[int]
    RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    RATE_HEAT_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIRST_FIELD_NUMBER: _ClassVar[int]
    GROUP_LAST_FIELD_NUMBER: _ClassVar[int]
    line: int
    count: int
    count_text: str
    heat: int
    branches: int
    branches_taken: int
    partly_run: bool
    recent: int
    rate_text: str
    rate_heat: int
    group_first: int
    group_last: int
    def __init__(self, line: _Optional[int] = ..., count: _Optional[int] = ..., count_text: _Optional[str] = ..., heat: _Optional[int] = ..., branches: _Optional[int] = ..., branches_taken: _Optional[int] = ..., partly_run: _Optional[bool] = ..., recent: _Optional[int] = ..., rate_text: _Optional[str] = ..., rate_heat: _Optional[int] = ..., group_first: _Optional[int] = ..., group_last: _Optional[int] = ...) -> None: ...

class FunctionCountView(_message.Message):
    __slots__ = ("name", "path", "first_line", "last_line", "calls", "calls_text", "lines", "lines_run", "has_host_cost", "host_self_text", "host_share_text", "recent_calls", "calls_rate_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    FIRST_LINE_FIELD_NUMBER: _ClassVar[int]
    LAST_LINE_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    CALLS_TEXT_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    LINES_RUN_FIELD_NUMBER: _ClassVar[int]
    HAS_HOST_COST_FIELD_NUMBER: _ClassVar[int]
    HOST_SELF_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    RECENT_CALLS_FIELD_NUMBER: _ClassVar[int]
    CALLS_RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    path: str
    first_line: int
    last_line: int
    calls: int
    calls_text: str
    lines: int
    lines_run: int
    has_host_cost: bool
    host_self_text: str
    host_share_text: str
    recent_calls: int
    calls_rate_text: str
    def __init__(self, name: _Optional[str] = ..., path: _Optional[str] = ..., first_line: _Optional[int] = ..., last_line: _Optional[int] = ..., calls: _Optional[int] = ..., calls_text: _Optional[str] = ..., lines: _Optional[int] = ..., lines_run: _Optional[int] = ..., has_host_cost: _Optional[bool] = ..., host_self_text: _Optional[str] = ..., host_share_text: _Optional[str] = ..., recent_calls: _Optional[int] = ..., calls_rate_text: _Optional[str] = ...) -> None: ...

class LineCountView(_message.Message):
    __slots__ = ("path", "counting", "is_counted", "lines", "functions", "since_us", "at_us", "since_text", "summary_text", "note", "window_us", "rate_window_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    IS_COUNTED_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    SINCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    WINDOW_US_FIELD_NUMBER: _ClassVar[int]
    RATE_WINDOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    counting: bool
    is_counted: bool
    lines: _containers.RepeatedCompositeFieldContainer[LineCountEntry]
    functions: _containers.RepeatedCompositeFieldContainer[FunctionCountView]
    since_us: int
    at_us: int
    since_text: str
    summary_text: str
    note: str
    window_us: int
    rate_window_text: str
    def __init__(self, path: _Optional[str] = ..., counting: _Optional[bool] = ..., is_counted: _Optional[bool] = ..., lines: _Optional[_Iterable[_Union[LineCountEntry, _Mapping]]] = ..., functions: _Optional[_Iterable[_Union[FunctionCountView, _Mapping]]] = ..., since_us: _Optional[int] = ..., at_us: _Optional[int] = ..., since_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., note: _Optional[str] = ..., window_us: _Optional[int] = ..., rate_window_text: _Optional[str] = ...) -> None: ...

class FileCoverage(_message.Message):
    __slots__ = ("path", "lines", "lines_run", "never_run", "share_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    LINES_RUN_FIELD_NUMBER: _ClassVar[int]
    NEVER_RUN_FIELD_NUMBER: _ClassVar[int]
    SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    lines: int
    lines_run: int
    never_run: int
    share_text: str
    def __init__(self, path: _Optional[str] = ..., lines: _Optional[int] = ..., lines_run: _Optional[int] = ..., never_run: _Optional[int] = ..., share_text: _Optional[str] = ...) -> None: ...

class CoverageView(_message.Message):
    __slots__ = ("counting", "files", "never_called", "lines", "lines_run", "share_text", "since_us", "at_us", "since_text", "summary_text", "note")
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    NEVER_CALLED_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    LINES_RUN_FIELD_NUMBER: _ClassVar[int]
    SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    SINCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    counting: bool
    files: _containers.RepeatedCompositeFieldContainer[FileCoverage]
    never_called: _containers.RepeatedCompositeFieldContainer[FunctionCountView]
    lines: int
    lines_run: int
    share_text: str
    since_us: int
    at_us: int
    since_text: str
    summary_text: str
    note: str
    def __init__(self, counting: _Optional[bool] = ..., files: _Optional[_Iterable[_Union[FileCoverage, _Mapping]]] = ..., never_called: _Optional[_Iterable[_Union[FunctionCountView, _Mapping]]] = ..., lines: _Optional[int] = ..., lines_run: _Optional[int] = ..., share_text: _Optional[str] = ..., since_us: _Optional[int] = ..., at_us: _Optional[int] = ..., since_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class HotLine(_message.Message):
    __slots__ = ("path", "line", "count", "count_text", "function", "recent", "rate_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    COUNT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    RECENT_FIELD_NUMBER: _ClassVar[int]
    RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    count: int
    count_text: str
    function: str
    recent: int
    rate_text: str
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., count: _Optional[int] = ..., count_text: _Optional[str] = ..., function: _Optional[str] = ..., recent: _Optional[int] = ..., rate_text: _Optional[str] = ...) -> None: ...

class HotspotsView(_message.Message):
    __slots__ = ("counting", "lines", "functions", "costly", "since_text", "note", "lines_by_rate", "functions_by_rate", "rate_window_text")
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    COSTLY_FIELD_NUMBER: _ClassVar[int]
    SINCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    LINES_BY_RATE_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_BY_RATE_FIELD_NUMBER: _ClassVar[int]
    RATE_WINDOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    counting: bool
    lines: _containers.RepeatedCompositeFieldContainer[HotLine]
    functions: _containers.RepeatedCompositeFieldContainer[FunctionCountView]
    costly: _containers.RepeatedCompositeFieldContainer[FunctionCountView]
    since_text: str
    note: str
    lines_by_rate: _containers.RepeatedCompositeFieldContainer[HotLine]
    functions_by_rate: _containers.RepeatedCompositeFieldContainer[FunctionCountView]
    rate_window_text: str
    def __init__(self, counting: _Optional[bool] = ..., lines: _Optional[_Iterable[_Union[HotLine, _Mapping]]] = ..., functions: _Optional[_Iterable[_Union[FunctionCountView, _Mapping]]] = ..., costly: _Optional[_Iterable[_Union[FunctionCountView, _Mapping]]] = ..., since_text: _Optional[str] = ..., note: _Optional[str] = ..., lines_by_rate: _Optional[_Iterable[_Union[HotLine, _Mapping]]] = ..., functions_by_rate: _Optional[_Iterable[_Union[FunctionCountView, _Mapping]]] = ..., rate_window_text: _Optional[str] = ...) -> None: ...

class BreakpointPlace(_message.Message):
    __slots__ = ("path", "line", "condition", "ignore_count", "disabled")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    IGNORE_COUNT_FIELD_NUMBER: _ClassVar[int]
    DISABLED_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    condition: str
    ignore_count: int
    disabled: bool
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., condition: _Optional[str] = ..., ignore_count: _Optional[int] = ..., disabled: _Optional[bool] = ...) -> None: ...

class DebugControl(_message.Message):
    __slots__ = ("attach", "detach", "resume", "step_over", "step_into", "step_out", "add_breakpoint", "remove_breakpoint", "halt", "run_to", "add_watchpoint", "remove_watchpoint", "change_breakpoint")
    ATTACH_FIELD_NUMBER: _ClassVar[int]
    DETACH_FIELD_NUMBER: _ClassVar[int]
    RESUME_FIELD_NUMBER: _ClassVar[int]
    STEP_OVER_FIELD_NUMBER: _ClassVar[int]
    STEP_INTO_FIELD_NUMBER: _ClassVar[int]
    STEP_OUT_FIELD_NUMBER: _ClassVar[int]
    ADD_BREAKPOINT_FIELD_NUMBER: _ClassVar[int]
    REMOVE_BREAKPOINT_FIELD_NUMBER: _ClassVar[int]
    HALT_FIELD_NUMBER: _ClassVar[int]
    RUN_TO_FIELD_NUMBER: _ClassVar[int]
    ADD_WATCHPOINT_FIELD_NUMBER: _ClassVar[int]
    REMOVE_WATCHPOINT_FIELD_NUMBER: _ClassVar[int]
    CHANGE_BREAKPOINT_FIELD_NUMBER: _ClassVar[int]
    attach: Empty
    detach: Empty
    resume: Empty
    step_over: Empty
    step_into: Empty
    step_out: Empty
    add_breakpoint: BreakpointPlace
    remove_breakpoint: int
    halt: Empty
    run_to: BreakpointPlace
    add_watchpoint: WatchpointRequest
    remove_watchpoint: int
    change_breakpoint: BreakpointChange
    def __init__(self, attach: _Optional[_Union[Empty, _Mapping]] = ..., detach: _Optional[_Union[Empty, _Mapping]] = ..., resume: _Optional[_Union[Empty, _Mapping]] = ..., step_over: _Optional[_Union[Empty, _Mapping]] = ..., step_into: _Optional[_Union[Empty, _Mapping]] = ..., step_out: _Optional[_Union[Empty, _Mapping]] = ..., add_breakpoint: _Optional[_Union[BreakpointPlace, _Mapping]] = ..., remove_breakpoint: _Optional[int] = ..., halt: _Optional[_Union[Empty, _Mapping]] = ..., run_to: _Optional[_Union[BreakpointPlace, _Mapping]] = ..., add_watchpoint: _Optional[_Union[WatchpointRequest, _Mapping]] = ..., remove_watchpoint: _Optional[int] = ..., change_breakpoint: _Optional[_Union[BreakpointChange, _Mapping]] = ...) -> None: ...

class BreakpointChange(_message.Message):
    __slots__ = ("number", "condition", "ignore_count", "enabled")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    IGNORE_COUNT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    number: int
    condition: str
    ignore_count: int
    enabled: bool
    def __init__(self, number: _Optional[int] = ..., condition: _Optional[str] = ..., ignore_count: _Optional[int] = ..., enabled: _Optional[bool] = ...) -> None: ...

class WatchpointRequest(_message.Message):
    __slots__ = ("variable_id", "access", "equals")
    VARIABLE_ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    EQUALS_FIELD_NUMBER: _ClassVar[int]
    variable_id: int
    access: WatchpointAccess
    equals: float
    def __init__(self, variable_id: _Optional[int] = ..., access: _Optional[_Union[WatchpointAccess, str]] = ..., equals: _Optional[float] = ...) -> None: ...

class WatchpointView(_message.Message):
    __slots__ = ("number", "variable_id", "path", "access", "equals", "hits", "enabled", "text")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    VARIABLE_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    EQUALS_FIELD_NUMBER: _ClassVar[int]
    HITS_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    number: int
    variable_id: int
    path: str
    access: WatchpointAccess
    equals: float
    hits: int
    enabled: bool
    text: str
    def __init__(self, number: _Optional[int] = ..., variable_id: _Optional[int] = ..., path: _Optional[str] = ..., access: _Optional[_Union[WatchpointAccess, str]] = ..., equals: _Optional[float] = ..., hits: _Optional[int] = ..., enabled: _Optional[bool] = ..., text: _Optional[str] = ...) -> None: ...

class HaltView(_message.Message):
    __slots__ = ("kind", "text", "short_text", "place", "breakpoint_number", "watchpoint_number", "trigger_id", "at_us")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SHORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    BREAKPOINT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    WATCHPOINT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    kind: HaltKind
    text: str
    short_text: str
    place: CodePlace
    breakpoint_number: int
    watchpoint_number: int
    trigger_id: int
    at_us: int
    def __init__(self, kind: _Optional[_Union[HaltKind, str]] = ..., text: _Optional[str] = ..., short_text: _Optional[str] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ..., breakpoint_number: _Optional[int] = ..., watchpoint_number: _Optional[int] = ..., trigger_id: _Optional[int] = ..., at_us: _Optional[int] = ...) -> None: ...

class DebugFrame(_message.Message):
    __slots__ = ("level", "function", "path", "line", "place_text")
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    PLACE_TEXT_FIELD_NUMBER: _ClassVar[int]
    level: int
    function: str
    path: str
    line: int
    place_text: str
    def __init__(self, level: _Optional[int] = ..., function: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., place_text: _Optional[str] = ...) -> None: ...

class BreakpointView(_message.Message):
    __slots__ = ("number", "path", "line", "resolved", "hits", "condition", "ignore_count", "enabled", "hits_text", "problem_text")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_FIELD_NUMBER: _ClassVar[int]
    HITS_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    IGNORE_COUNT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    HITS_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    number: int
    path: str
    line: int
    resolved: bool
    hits: int
    condition: str
    ignore_count: int
    enabled: bool
    hits_text: str
    problem_text: str
    def __init__(self, number: _Optional[int] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., resolved: _Optional[bool] = ..., hits: _Optional[int] = ..., condition: _Optional[str] = ..., ignore_count: _Optional[int] = ..., enabled: _Optional[bool] = ..., hits_text: _Optional[str] = ..., problem_text: _Optional[str] = ...) -> None: ...

class DebugVariable(_message.Message):
    __slots__ = ("name", "value", "type")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    type: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[str] = ..., type: _Optional[str] = ...) -> None: ...

class DebugView(_message.Message):
    __slots__ = ("available", "attached", "stopped", "status_text", "stopped_at", "breakpoints", "frames", "variables", "note", "watchpoints", "watchpoint_slots", "slots_text", "halt", "breakpoint_slots", "breakpoint_slots_text")
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    ATTACHED_FIELD_NUMBER: _ClassVar[int]
    STOPPED_FIELD_NUMBER: _ClassVar[int]
    STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    STOPPED_AT_FIELD_NUMBER: _ClassVar[int]
    BREAKPOINTS_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    VARIABLES_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    WATCHPOINTS_FIELD_NUMBER: _ClassVar[int]
    WATCHPOINT_SLOTS_FIELD_NUMBER: _ClassVar[int]
    SLOTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    HALT_FIELD_NUMBER: _ClassVar[int]
    BREAKPOINT_SLOTS_FIELD_NUMBER: _ClassVar[int]
    BREAKPOINT_SLOTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    available: bool
    attached: bool
    stopped: bool
    status_text: str
    stopped_at: DebugFrame
    breakpoints: _containers.RepeatedCompositeFieldContainer[BreakpointView]
    frames: _containers.RepeatedCompositeFieldContainer[DebugFrame]
    variables: _containers.RepeatedCompositeFieldContainer[DebugVariable]
    note: str
    watchpoints: _containers.RepeatedCompositeFieldContainer[WatchpointView]
    watchpoint_slots: int
    slots_text: str
    halt: HaltView
    breakpoint_slots: int
    breakpoint_slots_text: str
    def __init__(self, available: _Optional[bool] = ..., attached: _Optional[bool] = ..., stopped: _Optional[bool] = ..., status_text: _Optional[str] = ..., stopped_at: _Optional[_Union[DebugFrame, _Mapping]] = ..., breakpoints: _Optional[_Iterable[_Union[BreakpointView, _Mapping]]] = ..., frames: _Optional[_Iterable[_Union[DebugFrame, _Mapping]]] = ..., variables: _Optional[_Iterable[_Union[DebugVariable, _Mapping]]] = ..., note: _Optional[str] = ..., watchpoints: _Optional[_Iterable[_Union[WatchpointView, _Mapping]]] = ..., watchpoint_slots: _Optional[int] = ..., slots_text: _Optional[str] = ..., halt: _Optional[_Union[HaltView, _Mapping]] = ..., breakpoint_slots: _Optional[int] = ..., breakpoint_slots_text: _Optional[str] = ...) -> None: ...

class PackageList(_message.Message):
    __slots__ = ("state", "problem_text", "command", "packages", "more_problems", "empty_text")
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    PACKAGES_FIELD_NUMBER: _ClassVar[int]
    MORE_PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    state: PackagesState
    problem_text: str
    command: str
    packages: _containers.RepeatedCompositeFieldContainer[PackageView]
    more_problems: int
    empty_text: str
    def __init__(self, state: _Optional[_Union[PackagesState, str]] = ..., problem_text: _Optional[str] = ..., command: _Optional[str] = ..., packages: _Optional[_Iterable[_Union[PackageView, _Mapping]]] = ..., more_problems: _Optional[int] = ..., empty_text: _Optional[str] = ...) -> None: ...

class PackageView(_message.Message):
    __slots__ = ("name", "version_text", "place_text", "origin_text", "provides_text", "provides_detail_text", "commit", "asked_text", "brought_by_text", "direct", "problem_text", "address", "folder_path")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_TEXT_FIELD_NUMBER: _ClassVar[int]
    PLACE_TEXT_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROVIDES_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROVIDES_DETAIL_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMMIT_FIELD_NUMBER: _ClassVar[int]
    ASKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    BROUGHT_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DIRECT_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FOLDER_PATH_FIELD_NUMBER: _ClassVar[int]
    name: str
    version_text: str
    place_text: str
    origin_text: str
    provides_text: str
    provides_detail_text: str
    commit: str
    asked_text: str
    brought_by_text: str
    direct: bool
    problem_text: str
    address: str
    folder_path: str
    def __init__(self, name: _Optional[str] = ..., version_text: _Optional[str] = ..., place_text: _Optional[str] = ..., origin_text: _Optional[str] = ..., provides_text: _Optional[str] = ..., provides_detail_text: _Optional[str] = ..., commit: _Optional[str] = ..., asked_text: _Optional[str] = ..., brought_by_text: _Optional[str] = ..., direct: _Optional[bool] = ..., problem_text: _Optional[str] = ..., address: _Optional[str] = ..., folder_path: _Optional[str] = ...) -> None: ...

class RestartRequest(_message.Message):
    __slots__ = ("rebuild", "time_model", "counting")
    REBUILD_FIELD_NUMBER: _ClassVar[int]
    TIME_MODEL_FIELD_NUMBER: _ClassVar[int]
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    rebuild: bool
    time_model: TimeModelChoice
    counting: bool
    def __init__(self, rebuild: _Optional[bool] = ..., time_model: _Optional[_Union[TimeModelChoice, _Mapping]] = ..., counting: _Optional[bool] = ...) -> None: ...

class BuildDiagnostic(_message.Message):
    __slots__ = ("path", "line", "column", "severity", "message")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COLUMN_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    column: int
    severity: str
    message: str
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., column: _Optional[int] = ..., severity: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class BuildResult(_message.Message):
    __slots__ = ("failed", "title_text", "summary_text", "diagnostics", "output", "command")
    FAILED_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DIAGNOSTICS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    failed: bool
    title_text: str
    summary_text: str
    diagnostics: _containers.RepeatedCompositeFieldContainer[BuildDiagnostic]
    output: str
    command: str
    def __init__(self, failed: _Optional[bool] = ..., title_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., diagnostics: _Optional[_Iterable[_Union[BuildDiagnostic, _Mapping]]] = ..., output: _Optional[str] = ..., command: _Optional[str] = ...) -> None: ...

class RestartView(_message.Message):
    __slots__ = ("phase", "can_restart", "restart_unavailable", "can_rebuild", "rebuild_unavailable", "last_build", "generation", "done_text", "refused_text", "refused_parameter", "pending_time_model_text", "counting", "can_count", "count_unavailable", "pending_build_text", "packages_state", "packages_problem_text", "packages_command", "sources_changed")
    PHASE_FIELD_NUMBER: _ClassVar[int]
    CAN_RESTART_FIELD_NUMBER: _ClassVar[int]
    RESTART_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    CAN_REBUILD_FIELD_NUMBER: _ClassVar[int]
    REBUILD_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    LAST_BUILD_FIELD_NUMBER: _ClassVar[int]
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    DONE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFUSED_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFUSED_PARAMETER_FIELD_NUMBER: _ClassVar[int]
    PENDING_TIME_MODEL_TEXT_FIELD_NUMBER: _ClassVar[int]
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    CAN_COUNT_FIELD_NUMBER: _ClassVar[int]
    COUNT_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    PENDING_BUILD_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACKAGES_STATE_FIELD_NUMBER: _ClassVar[int]
    PACKAGES_PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACKAGES_COMMAND_FIELD_NUMBER: _ClassVar[int]
    SOURCES_CHANGED_FIELD_NUMBER: _ClassVar[int]
    phase: RestartPhase
    can_restart: bool
    restart_unavailable: str
    can_rebuild: bool
    rebuild_unavailable: str
    last_build: BuildResult
    generation: int
    done_text: str
    refused_text: str
    refused_parameter: str
    pending_time_model_text: str
    counting: bool
    can_count: bool
    count_unavailable: str
    pending_build_text: str
    packages_state: PackagesState
    packages_problem_text: str
    packages_command: str
    sources_changed: bool
    def __init__(self, phase: _Optional[_Union[RestartPhase, str]] = ..., can_restart: _Optional[bool] = ..., restart_unavailable: _Optional[str] = ..., can_rebuild: _Optional[bool] = ..., rebuild_unavailable: _Optional[str] = ..., last_build: _Optional[_Union[BuildResult, _Mapping]] = ..., generation: _Optional[int] = ..., done_text: _Optional[str] = ..., refused_text: _Optional[str] = ..., refused_parameter: _Optional[str] = ..., pending_time_model_text: _Optional[str] = ..., counting: _Optional[bool] = ..., can_count: _Optional[bool] = ..., count_unavailable: _Optional[str] = ..., pending_build_text: _Optional[str] = ..., packages_state: _Optional[_Union[PackagesState, str]] = ..., packages_problem_text: _Optional[str] = ..., packages_command: _Optional[str] = ..., sources_changed: _Optional[bool] = ...) -> None: ...

class CrashView(_message.Message):
    __slots__ = ("crash_id", "title_text", "at_text", "failure", "advice_text", "repeat_text", "report_title", "report_text", "status_text", "copy_text")
    CRASH_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    AT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAILURE_FIELD_NUMBER: _ClassVar[int]
    ADVICE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REPEAT_TEXT_FIELD_NUMBER: _ClassVar[int]
    REPORT_TITLE_FIELD_NUMBER: _ClassVar[int]
    REPORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATUS_TEXT_FIELD_NUMBER: _ClassVar[int]
    COPY_TEXT_FIELD_NUMBER: _ClassVar[int]
    crash_id: int
    title_text: str
    at_text: str
    failure: ScenarioFailure
    advice_text: str
    repeat_text: str
    report_title: str
    report_text: str
    status_text: str
    copy_text: str
    def __init__(self, crash_id: _Optional[int] = ..., title_text: _Optional[str] = ..., at_text: _Optional[str] = ..., failure: _Optional[_Union[ScenarioFailure, _Mapping]] = ..., advice_text: _Optional[str] = ..., repeat_text: _Optional[str] = ..., report_title: _Optional[str] = ..., report_text: _Optional[str] = ..., status_text: _Optional[str] = ..., copy_text: _Optional[str] = ...) -> None: ...

class PowerCutSweepRequest(_message.Message):
    __slots__ = ("every_bytes", "during", "off_for_us", "total_bytes")
    EVERY_BYTES_FIELD_NUMBER: _ClassVar[int]
    DURING_FIELD_NUMBER: _ClassVar[int]
    OFF_FOR_US_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    every_bytes: int
    during: FlashActivity
    off_for_us: int
    total_bytes: int
    def __init__(self, every_bytes: _Optional[int] = ..., during: _Optional[_Union[FlashActivity, str]] = ..., off_for_us: _Optional[int] = ..., total_bytes: _Optional[int] = ...) -> None: ...

class PowerCutSweepView(_message.Message):
    __slots__ = ("python_text", "total_bytes", "points", "points_text", "note")
    PYTHON_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    POINTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    python_text: str
    total_bytes: int
    points: int
    points_text: str
    note: str
    def __init__(self, python_text: _Optional[str] = ..., total_bytes: _Optional[int] = ..., points: _Optional[int] = ..., points_text: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class ArchitectureRequest(_message.Message):
    __slots__ = ("known_revision", "path", "image")
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    known_revision: int
    path: str
    image: str
    def __init__(self, known_revision: _Optional[int] = ..., path: _Optional[str] = ..., image: _Optional[str] = ...) -> None: ...

class IndexProgress(_message.Message):
    __slots__ = ("files_read", "files_total", "complete", "text", "unreadable")
    FILES_READ_FIELD_NUMBER: _ClassVar[int]
    FILES_TOTAL_FIELD_NUMBER: _ClassVar[int]
    COMPLETE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    UNREADABLE_FIELD_NUMBER: _ClassVar[int]
    files_read: int
    files_total: int
    complete: bool
    text: str
    unreadable: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, files_read: _Optional[int] = ..., files_total: _Optional[int] = ..., complete: _Optional[bool] = ..., text: _Optional[str] = ..., unreadable: _Optional[_Iterable[str]] = ...) -> None: ...

class MeasureDescription(_message.Message):
    __slots__ = ("key", "title", "description", "judged")
    KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    JUDGED_FIELD_NUMBER: _ClassVar[int]
    key: str
    title: str
    description: str
    judged: bool
    def __init__(self, key: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., judged: _Optional[bool] = ...) -> None: ...

class MeasureValue(_message.Message):
    __slots__ = ("key", "value", "value_text", "tier", "limit_text", "explanation")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    TIER_FIELD_NUMBER: _ClassVar[int]
    LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    EXPLANATION_FIELD_NUMBER: _ClassVar[int]
    key: str
    value: float
    value_text: str
    tier: Tier
    limit_text: str
    explanation: str
    def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ..., tier: _Optional[_Union[Tier, str]] = ..., limit_text: _Optional[str] = ..., explanation: _Optional[str] = ...) -> None: ...

class FunctionMeasures(_message.Message):
    __slots__ = ("name", "signature", "path", "first_line", "last_line", "module", "is_static", "measures", "worst_tier")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    FIRST_LINE_FIELD_NUMBER: _ClassVar[int]
    LAST_LINE_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    IS_STATIC_FIELD_NUMBER: _ClassVar[int]
    MEASURES_FIELD_NUMBER: _ClassVar[int]
    WORST_TIER_FIELD_NUMBER: _ClassVar[int]
    name: str
    signature: str
    path: str
    first_line: int
    last_line: int
    module: str
    is_static: bool
    measures: _containers.RepeatedCompositeFieldContainer[MeasureValue]
    worst_tier: Tier
    def __init__(self, name: _Optional[str] = ..., signature: _Optional[str] = ..., path: _Optional[str] = ..., first_line: _Optional[int] = ..., last_line: _Optional[int] = ..., module: _Optional[str] = ..., is_static: _Optional[bool] = ..., measures: _Optional[_Iterable[_Union[MeasureValue, _Mapping]]] = ..., worst_tier: _Optional[_Union[Tier, str]] = ...) -> None: ...

class FunctionMetricsView(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "profile", "measures", "functions", "note")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    MEASURES_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    profile: str
    measures: _containers.RepeatedCompositeFieldContainer[MeasureDescription]
    functions: _containers.RepeatedCompositeFieldContainer[FunctionMeasures]
    note: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., profile: _Optional[str] = ..., measures: _Optional[_Iterable[_Union[MeasureDescription, _Mapping]]] = ..., functions: _Optional[_Iterable[_Union[FunctionMeasures, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class FileMeasures(_message.Message):
    __slots__ = ("path", "display_path", "module", "measures", "worst_tier")
    PATH_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_PATH_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    MEASURES_FIELD_NUMBER: _ClassVar[int]
    WORST_TIER_FIELD_NUMBER: _ClassVar[int]
    path: str
    display_path: str
    module: str
    measures: _containers.RepeatedCompositeFieldContainer[MeasureValue]
    worst_tier: Tier
    def __init__(self, path: _Optional[str] = ..., display_path: _Optional[str] = ..., module: _Optional[str] = ..., measures: _Optional[_Iterable[_Union[MeasureValue, _Mapping]]] = ..., worst_tier: _Optional[_Union[Tier, str]] = ...) -> None: ...

class FileMetricsView(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "profile", "measures", "files")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    MEASURES_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    profile: str
    measures: _containers.RepeatedCompositeFieldContainer[MeasureDescription]
    files: _containers.RepeatedCompositeFieldContainer[FileMeasures]
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., profile: _Optional[str] = ..., measures: _Optional[_Iterable[_Union[MeasureDescription, _Mapping]]] = ..., files: _Optional[_Iterable[_Union[FileMeasures, _Mapping]]] = ...) -> None: ...

class ArchitectureFocus(_message.Message):
    __slots__ = ("node_id", "focus", "depth", "kinds", "known_revision", "weights", "context_id", "image")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    FOCUS_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    WEIGHTS_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    focus: str
    depth: int
    kinds: _containers.RepeatedScalarFieldContainer[str]
    known_revision: int
    weights: EdgeWeights
    context_id: str
    image: str
    def __init__(self, node_id: _Optional[str] = ..., focus: _Optional[str] = ..., depth: _Optional[int] = ..., kinds: _Optional[_Iterable[str]] = ..., known_revision: _Optional[int] = ..., weights: _Optional[_Union[EdgeWeights, str]] = ..., context_id: _Optional[str] = ..., image: _Optional[str] = ...) -> None: ...

class ArchitectureCrumb(_message.Message):
    __slots__ = ("node_id", "title", "kind")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    title: str
    kind: str
    def __init__(self, node_id: _Optional[str] = ..., title: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class ArchitectureBand(_message.Message):
    __slots__ = ("name", "title", "is_scope", "proposed")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    IS_SCOPE_FIELD_NUMBER: _ClassVar[int]
    PROPOSED_FIELD_NUMBER: _ClassVar[int]
    name: str
    title: str
    is_scope: bool
    proposed: bool
    def __init__(self, name: _Optional[str] = ..., title: _Optional[str] = ..., is_scope: _Optional[bool] = ..., proposed: _Optional[bool] = ...) -> None: ...

class ArchitectureNode(_message.Message):
    __slots__ = ("node_id", "kind", "title", "band", "metrics_text", "critical", "noticeable", "cycle_id", "has_children", "path", "line", "ring", "caption", "worst_tier", "contexts_text", "run_calls", "run_calls_text")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BAND_FIELD_NUMBER: _ClassVar[int]
    METRICS_TEXT_FIELD_NUMBER: _ClassVar[int]
    CRITICAL_FIELD_NUMBER: _ClassVar[int]
    NOTICEABLE_FIELD_NUMBER: _ClassVar[int]
    CYCLE_ID_FIELD_NUMBER: _ClassVar[int]
    HAS_CHILDREN_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    RING_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    WORST_TIER_FIELD_NUMBER: _ClassVar[int]
    CONTEXTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_CALLS_FIELD_NUMBER: _ClassVar[int]
    RUN_CALLS_TEXT_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    kind: str
    title: str
    band: int
    metrics_text: str
    critical: int
    noticeable: int
    cycle_id: str
    has_children: bool
    path: str
    line: int
    ring: int
    caption: str
    worst_tier: Tier
    contexts_text: str
    run_calls: int
    run_calls_text: str
    def __init__(self, node_id: _Optional[str] = ..., kind: _Optional[str] = ..., title: _Optional[str] = ..., band: _Optional[int] = ..., metrics_text: _Optional[str] = ..., critical: _Optional[int] = ..., noticeable: _Optional[int] = ..., cycle_id: _Optional[str] = ..., has_children: _Optional[bool] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., ring: _Optional[int] = ..., caption: _Optional[str] = ..., worst_tier: _Optional[_Union[Tier, str]] = ..., contexts_text: _Optional[str] = ..., run_calls: _Optional[int] = ..., run_calls_text: _Optional[str] = ...) -> None: ...

class ArchitectureEdge(_message.Message):
    __slots__ = ("edge_id", "from_id", "to_id", "weight", "kinds_text", "direction", "violation", "exception", "cycle_id", "in_cut", "run_calls", "run_calls_text", "run")
    EDGE_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_ID_FIELD_NUMBER: _ClassVar[int]
    TO_ID_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    KINDS_TEXT_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    VIOLATION_FIELD_NUMBER: _ClassVar[int]
    EXCEPTION_FIELD_NUMBER: _ClassVar[int]
    CYCLE_ID_FIELD_NUMBER: _ClassVar[int]
    IN_CUT_FIELD_NUMBER: _ClassVar[int]
    RUN_CALLS_FIELD_NUMBER: _ClassVar[int]
    RUN_CALLS_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_FIELD_NUMBER: _ClassVar[int]
    edge_id: str
    from_id: str
    to_id: str
    weight: int
    kinds_text: str
    direction: str
    violation: str
    exception: str
    cycle_id: str
    in_cut: bool
    run_calls: int
    run_calls_text: str
    run: EdgeRun
    def __init__(self, edge_id: _Optional[str] = ..., from_id: _Optional[str] = ..., to_id: _Optional[str] = ..., weight: _Optional[int] = ..., kinds_text: _Optional[str] = ..., direction: _Optional[str] = ..., violation: _Optional[str] = ..., exception: _Optional[str] = ..., cycle_id: _Optional[str] = ..., in_cut: _Optional[bool] = ..., run_calls: _Optional[int] = ..., run_calls_text: _Optional[str] = ..., run: _Optional[_Union[EdgeRun, str]] = ...) -> None: ...

class ArchitectureCycle(_message.Message):
    __slots__ = ("cycle_id", "text")
    CYCLE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    cycle_id: str
    text: str
    def __init__(self, cycle_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class ArchitectureGraph(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "crumbs", "bands", "nodes", "edges", "cycles", "banner", "shown_text", "run_text", "run_available", "contexts")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    CRUMBS_FIELD_NUMBER: _ClassVar[int]
    BANDS_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    CYCLES_FIELD_NUMBER: _ClassVar[int]
    BANNER_FIELD_NUMBER: _ClassVar[int]
    SHOWN_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    crumbs: _containers.RepeatedCompositeFieldContainer[ArchitectureCrumb]
    bands: _containers.RepeatedCompositeFieldContainer[ArchitectureBand]
    nodes: _containers.RepeatedCompositeFieldContainer[ArchitectureNode]
    edges: _containers.RepeatedCompositeFieldContainer[ArchitectureEdge]
    cycles: _containers.RepeatedCompositeFieldContainer[ArchitectureCycle]
    banner: str
    shown_text: str
    run_text: str
    run_available: bool
    contexts: _containers.RepeatedCompositeFieldContainer[ExecutionContextChoice]
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., crumbs: _Optional[_Iterable[_Union[ArchitectureCrumb, _Mapping]]] = ..., bands: _Optional[_Iterable[_Union[ArchitectureBand, _Mapping]]] = ..., nodes: _Optional[_Iterable[_Union[ArchitectureNode, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[ArchitectureEdge, _Mapping]]] = ..., cycles: _Optional[_Iterable[_Union[ArchitectureCycle, _Mapping]]] = ..., banner: _Optional[str] = ..., shown_text: _Optional[str] = ..., run_text: _Optional[str] = ..., run_available: _Optional[bool] = ..., contexts: _Optional[_Iterable[_Union[ExecutionContextChoice, _Mapping]]] = ...) -> None: ...

class ExecutionContextChoice(_message.Message):
    __slots__ = ("context_id", "title", "kind")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    title: str
    kind: ContextKind
    def __init__(self, context_id: _Optional[str] = ..., title: _Optional[str] = ..., kind: _Optional[_Union[ContextKind, str]] = ...) -> None: ...

class FindingFilter(_message.Message):
    __slots__ = ("node_id", "known_revision", "image")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    known_revision: int
    image: str
    def __init__(self, node_id: _Optional[str] = ..., known_revision: _Optional[int] = ..., image: _Optional[str] = ...) -> None: ...

class CodePlace(_message.Message):
    __slots__ = ("path", "line", "kind", "what")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    WHAT_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    kind: str
    what: str
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., kind: _Optional[str] = ..., what: _Optional[str] = ...) -> None: ...

class CodeLine(_message.Message):
    __slots__ = ("path", "line")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ...) -> None: ...

class CallSiteRequest(_message.Message):
    __slots__ = ("call_sites", "image")
    CALL_SITES_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    call_sites: _containers.RepeatedScalarFieldContainer[int]
    image: str
    def __init__(self, call_sites: _Optional[_Iterable[int]] = ..., image: _Optional[str] = ...) -> None: ...

class CallSite(_message.Message):
    __slots__ = ("call_site", "path", "line", "function", "place_text")
    CALL_SITE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    PLACE_TEXT_FIELD_NUMBER: _ClassVar[int]
    call_site: int
    path: str
    line: int
    function: str
    place_text: str
    def __init__(self, call_site: _Optional[int] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., function: _Optional[str] = ..., place_text: _Optional[str] = ...) -> None: ...

class CallSiteList(_message.Message):
    __slots__ = ("sites",)
    SITES_FIELD_NUMBER: _ClassVar[int]
    sites: _containers.RepeatedCompositeFieldContainer[CallSite]
    def __init__(self, sites: _Optional[_Iterable[_Union[CallSite, _Mapping]]] = ...) -> None: ...

class ArchitectureFinding(_message.Message):
    __slots__ = ("key", "kind", "severity", "title", "explanation", "places", "node_ids", "edge_ids", "function", "state", "note", "evidence", "evidence_text", "interrupt_source_id", "evidence_event_seq", "context_ids", "evidence_sim_us", "interrupt_source_name")
    KEY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EXPLANATION_FIELD_NUMBER: _ClassVar[int]
    PLACES_FIELD_NUMBER: _ClassVar[int]
    NODE_IDS_FIELD_NUMBER: _ClassVar[int]
    EDGE_IDS_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_IDS_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_SIM_US_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    key: str
    kind: str
    severity: Tier
    title: str
    explanation: str
    places: _containers.RepeatedCompositeFieldContainer[CodePlace]
    node_ids: _containers.RepeatedScalarFieldContainer[str]
    edge_ids: _containers.RepeatedScalarFieldContainer[str]
    function: str
    state: str
    note: str
    evidence: FindingEvidence
    evidence_text: str
    interrupt_source_id: int
    evidence_event_seq: int
    context_ids: _containers.RepeatedScalarFieldContainer[str]
    evidence_sim_us: int
    interrupt_source_name: str
    def __init__(self, key: _Optional[str] = ..., kind: _Optional[str] = ..., severity: _Optional[_Union[Tier, str]] = ..., title: _Optional[str] = ..., explanation: _Optional[str] = ..., places: _Optional[_Iterable[_Union[CodePlace, _Mapping]]] = ..., node_ids: _Optional[_Iterable[str]] = ..., edge_ids: _Optional[_Iterable[str]] = ..., function: _Optional[str] = ..., state: _Optional[str] = ..., note: _Optional[str] = ..., evidence: _Optional[_Union[FindingEvidence, str]] = ..., evidence_text: _Optional[str] = ..., interrupt_source_id: _Optional[int] = ..., evidence_event_seq: _Optional[int] = ..., context_ids: _Optional[_Iterable[str]] = ..., evidence_sim_us: _Optional[int] = ..., interrupt_source_name: _Optional[str] = ...) -> None: ...

class IsrContextRequest(_message.Message):
    __slots__ = ("context_id", "known_revision", "image")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    known_revision: int
    image: str
    def __init__(self, context_id: _Optional[str] = ..., known_revision: _Optional[int] = ..., image: _Optional[str] = ...) -> None: ...

class ExecutionContext(_message.Message):
    __slots__ = ("context_id", "kind", "title", "root_function", "path", "line", "origins", "origin_text", "source_name", "source_id", "priority_text", "functions", "reach_text", "run_text", "critical", "noticeable", "note", "stack_text")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ROOT_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    ORIGINS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_TEXT_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    REACH_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_TEXT_FIELD_NUMBER: _ClassVar[int]
    CRITICAL_FIELD_NUMBER: _ClassVar[int]
    NOTICEABLE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    STACK_TEXT_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    kind: ContextKind
    title: str
    root_function: str
    path: str
    line: int
    origins: _containers.RepeatedScalarFieldContainer[IsrOrigin]
    origin_text: str
    source_name: str
    source_id: int
    priority_text: str
    functions: int
    reach_text: str
    run_text: str
    critical: int
    noticeable: int
    note: str
    stack_text: str
    def __init__(self, context_id: _Optional[str] = ..., kind: _Optional[_Union[ContextKind, str]] = ..., title: _Optional[str] = ..., root_function: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., origins: _Optional[_Iterable[_Union[IsrOrigin, str]]] = ..., origin_text: _Optional[str] = ..., source_name: _Optional[str] = ..., source_id: _Optional[int] = ..., priority_text: _Optional[str] = ..., functions: _Optional[int] = ..., reach_text: _Optional[str] = ..., run_text: _Optional[str] = ..., critical: _Optional[int] = ..., noticeable: _Optional[int] = ..., note: _Optional[str] = ..., stack_text: _Optional[str] = ...) -> None: ...

class ReachedFunction(_message.Message):
    __slots__ = ("function", "module", "path", "line", "depth", "via", "context_ids", "by_pointer")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    VIA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_IDS_FIELD_NUMBER: _ClassVar[int]
    BY_POINTER_FIELD_NUMBER: _ClassVar[int]
    function: str
    module: str
    path: str
    line: int
    depth: int
    via: str
    context_ids: _containers.RepeatedScalarFieldContainer[str]
    by_pointer: bool
    def __init__(self, function: _Optional[str] = ..., module: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., depth: _Optional[int] = ..., via: _Optional[str] = ..., context_ids: _Optional[_Iterable[str]] = ..., by_pointer: _Optional[bool] = ...) -> None: ...

class SharedAccess(_message.Message):
    __slots__ = ("context_id", "function", "kind_text", "place", "locked", "lock_text")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCK_TEXT_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    function: str
    kind_text: str
    place: CodePlace
    locked: bool
    lock_text: str
    def __init__(self, context_id: _Optional[str] = ..., function: _Optional[str] = ..., kind_text: _Optional[str] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ..., locked: _Optional[bool] = ..., lock_text: _Optional[str] = ...) -> None: ...

class SharedVariable(_message.Message):
    __slots__ = ("variable", "module", "type_text", "is_volatile", "is_atomic", "bytes", "width_text", "context_ids", "accesses", "finding_keys", "worst_tier", "evidence", "evidence_text", "evidence_event_seq", "interrupt_source_id", "evidence_sim_us", "interrupt_source_name")
    VARIABLE_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    TYPE_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_VOLATILE_FIELD_NUMBER: _ClassVar[int]
    IS_ATOMIC_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    WIDTH_TEXT_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_IDS_FIELD_NUMBER: _ClassVar[int]
    ACCESSES_FIELD_NUMBER: _ClassVar[int]
    FINDING_KEYS_FIELD_NUMBER: _ClassVar[int]
    WORST_TIER_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_SIM_US_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    variable: str
    module: str
    type_text: str
    is_volatile: bool
    is_atomic: bool
    bytes: int
    width_text: str
    context_ids: _containers.RepeatedScalarFieldContainer[str]
    accesses: _containers.RepeatedCompositeFieldContainer[SharedAccess]
    finding_keys: _containers.RepeatedScalarFieldContainer[str]
    worst_tier: Tier
    evidence: FindingEvidence
    evidence_text: str
    evidence_event_seq: int
    interrupt_source_id: int
    evidence_sim_us: int
    interrupt_source_name: str
    def __init__(self, variable: _Optional[str] = ..., module: _Optional[str] = ..., type_text: _Optional[str] = ..., is_volatile: _Optional[bool] = ..., is_atomic: _Optional[bool] = ..., bytes: _Optional[int] = ..., width_text: _Optional[str] = ..., context_ids: _Optional[_Iterable[str]] = ..., accesses: _Optional[_Iterable[_Union[SharedAccess, _Mapping]]] = ..., finding_keys: _Optional[_Iterable[str]] = ..., worst_tier: _Optional[_Union[Tier, str]] = ..., evidence: _Optional[_Union[FindingEvidence, str]] = ..., evidence_text: _Optional[str] = ..., evidence_event_seq: _Optional[int] = ..., interrupt_source_id: _Optional[int] = ..., evidence_sim_us: _Optional[int] = ..., interrupt_source_name: _Optional[str] = ...) -> None: ...

class IsrContextView(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "contexts", "chosen_id", "functions", "shared", "locks_text", "word_text", "run_text", "state_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    CONTEXTS_FIELD_NUMBER: _ClassVar[int]
    CHOSEN_ID_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    SHARED_FIELD_NUMBER: _ClassVar[int]
    LOCKS_TEXT_FIELD_NUMBER: _ClassVar[int]
    WORD_TEXT_FIELD_NUMBER: _ClassVar[int]
    RUN_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    contexts: _containers.RepeatedCompositeFieldContainer[ExecutionContext]
    chosen_id: str
    functions: _containers.RepeatedCompositeFieldContainer[ReachedFunction]
    shared: _containers.RepeatedCompositeFieldContainer[SharedVariable]
    locks_text: str
    word_text: str
    run_text: str
    state_text: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., contexts: _Optional[_Iterable[_Union[ExecutionContext, _Mapping]]] = ..., chosen_id: _Optional[str] = ..., functions: _Optional[_Iterable[_Union[ReachedFunction, _Mapping]]] = ..., shared: _Optional[_Iterable[_Union[SharedVariable, _Mapping]]] = ..., locks_text: _Optional[str] = ..., word_text: _Optional[str] = ..., run_text: _Optional[str] = ..., state_text: _Optional[str] = ...) -> None: ...

class HotspotPoint(_message.Message):
    __slots__ = ("function", "module", "path", "line", "cognitive", "cognitive_text", "calls_per_second", "rate_text", "tier", "quadrant", "code_lines")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COGNITIVE_FIELD_NUMBER: _ClassVar[int]
    COGNITIVE_TEXT_FIELD_NUMBER: _ClassVar[int]
    CALLS_PER_SECOND_FIELD_NUMBER: _ClassVar[int]
    RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    TIER_FIELD_NUMBER: _ClassVar[int]
    QUADRANT_FIELD_NUMBER: _ClassVar[int]
    CODE_LINES_FIELD_NUMBER: _ClassVar[int]
    function: str
    module: str
    path: str
    line: int
    cognitive: float
    cognitive_text: str
    calls_per_second: float
    rate_text: str
    tier: Tier
    quadrant: int
    code_lines: int
    def __init__(self, function: _Optional[str] = ..., module: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., cognitive: _Optional[float] = ..., cognitive_text: _Optional[str] = ..., calls_per_second: _Optional[float] = ..., rate_text: _Optional[str] = ..., tier: _Optional[_Union[Tier, str]] = ..., quadrant: _Optional[int] = ..., code_lines: _Optional[int] = ...) -> None: ...

class HotspotQuadrant(_message.Message):
    __slots__ = ("quadrant", "title", "text", "functions")
    QUADRANT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    quadrant: int
    title: str
    text: str
    functions: int
    def __init__(self, quadrant: _Optional[int] = ..., title: _Optional[str] = ..., text: _Optional[str] = ..., functions: _Optional[int] = ...) -> None: ...

class HotspotMatrixView(_message.Message):
    __slots__ = ("revision", "unchanged", "cognitive_limit", "cognitive_limit_text", "rate_limit", "rate_limit_text", "quadrants", "points", "source_text", "state_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    COGNITIVE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    COGNITIVE_LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    RATE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    RATE_LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    QUADRANTS_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    cognitive_limit: float
    cognitive_limit_text: str
    rate_limit: float
    rate_limit_text: str
    quadrants: _containers.RepeatedCompositeFieldContainer[HotspotQuadrant]
    points: _containers.RepeatedCompositeFieldContainer[HotspotPoint]
    source_text: str
    state_text: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., cognitive_limit: _Optional[float] = ..., cognitive_limit_text: _Optional[str] = ..., rate_limit: _Optional[float] = ..., rate_limit_text: _Optional[str] = ..., quadrants: _Optional[_Iterable[_Union[HotspotQuadrant, _Mapping]]] = ..., points: _Optional[_Iterable[_Union[HotspotPoint, _Mapping]]] = ..., source_text: _Optional[str] = ..., state_text: _Optional[str] = ...) -> None: ...

class ModuleUsageRequest(_message.Message):
    __slots__ = ("module", "image")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    module: str
    image: str
    def __init__(self, module: _Optional[str] = ..., image: _Optional[str] = ...) -> None: ...

class FunctionUsageView(_message.Message):
    __slots__ = ("name", "path", "line", "counted", "calls", "calls_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COUNTED_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    CALLS_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    path: str
    line: int
    counted: bool
    calls: int
    calls_text: str
    def __init__(self, name: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., counted: _Optional[bool] = ..., calls: _Optional[int] = ..., calls_text: _Optional[str] = ...) -> None: ...

class ModuleUsageViewEntry(_message.Message):
    __slots__ = ("module_id", "name", "layer", "state", "state_text", "public_functions", "functions_run", "calls", "functions")
    MODULE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LAYER_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_RUN_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    module_id: str
    name: str
    layer: str
    state: ModuleUsageState
    state_text: str
    public_functions: int
    functions_run: int
    calls: int
    functions: _containers.RepeatedCompositeFieldContainer[FunctionUsageView]
    def __init__(self, module_id: _Optional[str] = ..., name: _Optional[str] = ..., layer: _Optional[str] = ..., state: _Optional[_Union[ModuleUsageState, str]] = ..., state_text: _Optional[str] = ..., public_functions: _Optional[int] = ..., functions_run: _Optional[int] = ..., calls: _Optional[int] = ..., functions: _Optional[_Iterable[_Union[FunctionUsageView, _Mapping]]] = ...) -> None: ...

class ModuleUsageView(_message.Message):
    __slots__ = ("counting", "progress", "used", "modules", "summary_text", "since_us", "at_us", "note")
    COUNTING_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    USED_FIELD_NUMBER: _ClassVar[int]
    MODULES_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    counting: bool
    progress: IndexProgress
    used: bool
    modules: _containers.RepeatedCompositeFieldContainer[ModuleUsageViewEntry]
    summary_text: str
    since_us: int
    at_us: int
    note: str
    def __init__(self, counting: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., used: _Optional[bool] = ..., modules: _Optional[_Iterable[_Union[ModuleUsageViewEntry, _Mapping]]] = ..., summary_text: _Optional[str] = ..., since_us: _Optional[int] = ..., at_us: _Optional[int] = ..., note: _Optional[str] = ...) -> None: ...

class StackRequest(_message.Message):
    __slots__ = ("context_id", "known_revision", "image")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    known_revision: int
    image: str
    def __init__(self, context_id: _Optional[str] = ..., known_revision: _Optional[int] = ..., image: _Optional[str] = ...) -> None: ...

class StackPathFrame(_message.Message):
    __slots__ = ("function", "module", "path", "line", "bytes", "bytes_text", "bytes_from", "dynamic", "never_ran", "by_pointer", "note")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    BYTES_TEXT_FIELD_NUMBER: _ClassVar[int]
    BYTES_FROM_FIELD_NUMBER: _ClassVar[int]
    DYNAMIC_FIELD_NUMBER: _ClassVar[int]
    NEVER_RAN_FIELD_NUMBER: _ClassVar[int]
    BY_POINTER_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    function: str
    module: str
    path: str
    line: int
    bytes: int
    bytes_text: str
    bytes_from: FrameBytes
    dynamic: bool
    never_ran: bool
    by_pointer: bool
    note: str
    def __init__(self, function: _Optional[str] = ..., module: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., bytes: _Optional[int] = ..., bytes_text: _Optional[str] = ..., bytes_from: _Optional[_Union[FrameBytes, str]] = ..., dynamic: _Optional[bool] = ..., never_ran: _Optional[bool] = ..., by_pointer: _Optional[bool] = ..., note: _Optional[str] = ...) -> None: ...

class StackEntry(_message.Message):
    __slots__ = ("context_id", "title", "worst_bytes", "worst_text", "bounded", "unbounded_text", "measured_bytes", "measured_text", "worst_path", "measured_path", "gap_text", "kind", "limit_bytes", "limit_text")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    WORST_BYTES_FIELD_NUMBER: _ClassVar[int]
    WORST_TEXT_FIELD_NUMBER: _ClassVar[int]
    BOUNDED_FIELD_NUMBER: _ClassVar[int]
    UNBOUNDED_TEXT_FIELD_NUMBER: _ClassVar[int]
    MEASURED_BYTES_FIELD_NUMBER: _ClassVar[int]
    MEASURED_TEXT_FIELD_NUMBER: _ClassVar[int]
    WORST_PATH_FIELD_NUMBER: _ClassVar[int]
    MEASURED_PATH_FIELD_NUMBER: _ClassVar[int]
    GAP_TEXT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LIMIT_BYTES_FIELD_NUMBER: _ClassVar[int]
    LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    context_id: str
    title: str
    worst_bytes: int
    worst_text: str
    bounded: bool
    unbounded_text: str
    measured_bytes: int
    measured_text: str
    worst_path: _containers.RepeatedCompositeFieldContainer[StackPathFrame]
    measured_path: _containers.RepeatedCompositeFieldContainer[StackPathFrame]
    gap_text: str
    kind: ContextKind
    limit_bytes: int
    limit_text: str
    def __init__(self, context_id: _Optional[str] = ..., title: _Optional[str] = ..., worst_bytes: _Optional[int] = ..., worst_text: _Optional[str] = ..., bounded: _Optional[bool] = ..., unbounded_text: _Optional[str] = ..., measured_bytes: _Optional[int] = ..., measured_text: _Optional[str] = ..., worst_path: _Optional[_Iterable[_Union[StackPathFrame, _Mapping]]] = ..., measured_path: _Optional[_Iterable[_Union[StackPathFrame, _Mapping]]] = ..., gap_text: _Optional[str] = ..., kind: _Optional[_Union[ContextKind, str]] = ..., limit_bytes: _Optional[int] = ..., limit_text: _Optional[str] = ...) -> None: ...

class StackWorstCaseView(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "entries", "chosen_id", "worst_bytes_from", "measured_bytes_from", "frames_text", "host_hint", "total_bytes", "total_text", "size_bytes", "size_text", "state_text", "produce_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    CHOSEN_ID_FIELD_NUMBER: _ClassVar[int]
    WORST_BYTES_FROM_FIELD_NUMBER: _ClassVar[int]
    MEASURED_BYTES_FROM_FIELD_NUMBER: _ClassVar[int]
    FRAMES_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_HINT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PRODUCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    entries: _containers.RepeatedCompositeFieldContainer[StackEntry]
    chosen_id: str
    worst_bytes_from: FrameBytes
    measured_bytes_from: FrameBytes
    frames_text: str
    host_hint: str
    total_bytes: int
    total_text: str
    size_bytes: int
    size_text: str
    state_text: str
    produce_text: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., entries: _Optional[_Iterable[_Union[StackEntry, _Mapping]]] = ..., chosen_id: _Optional[str] = ..., worst_bytes_from: _Optional[_Union[FrameBytes, str]] = ..., measured_bytes_from: _Optional[_Union[FrameBytes, str]] = ..., frames_text: _Optional[str] = ..., host_hint: _Optional[str] = ..., total_bytes: _Optional[int] = ..., total_text: _Optional[str] = ..., size_bytes: _Optional[int] = ..., size_text: _Optional[str] = ..., state_text: _Optional[str] = ..., produce_text: _Optional[str] = ...) -> None: ...

class HistoryRequest(_message.Message):
    __slots__ = ("last", "known_revision", "image")
    LAST_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    last: int
    known_revision: int
    image: str
    def __init__(self, last: _Optional[int] = ..., known_revision: _Optional[int] = ..., image: _Optional[str] = ...) -> None: ...

class HistoryValue(_message.Message):
    __slots__ = ("series", "value", "value_text")
    SERIES_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    series: str
    value: float
    value_text: str
    def __init__(self, series: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class HistorySeries(_message.Message):
    __slots__ = ("series", "title", "unit_text", "shown_by_default")
    SERIES_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    UNIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHOWN_BY_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    series: str
    title: str
    unit_text: str
    shown_by_default: bool
    def __init__(self, series: _Optional[str] = ..., title: _Optional[str] = ..., unit_text: _Optional[str] = ..., shown_by_default: _Optional[bool] = ...) -> None: ...

class HistoryRun(_message.Message):
    __slots__ = ("run_id", "at_unix_s", "label", "commit", "source_text", "summary_text", "values")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AT_UNIX_S_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    COMMIT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    at_unix_s: int
    label: str
    commit: str
    source_text: str
    summary_text: str
    values: _containers.RepeatedCompositeFieldContainer[HistoryValue]
    def __init__(self, run_id: _Optional[str] = ..., at_unix_s: _Optional[int] = ..., label: _Optional[str] = ..., commit: _Optional[str] = ..., source_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., values: _Optional[_Iterable[_Union[HistoryValue, _Mapping]]] = ...) -> None: ...

class ArchitectureHistory(_message.Message):
    __slots__ = ("revision", "unchanged", "series", "runs", "path_text", "state_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    SERIES_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    PATH_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    series: _containers.RepeatedCompositeFieldContainer[HistorySeries]
    runs: _containers.RepeatedCompositeFieldContainer[HistoryRun]
    path_text: str
    state_text: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., series: _Optional[_Iterable[_Union[HistorySeries, _Mapping]]] = ..., runs: _Optional[_Iterable[_Union[HistoryRun, _Mapping]]] = ..., path_text: _Optional[str] = ..., state_text: _Optional[str] = ...) -> None: ...

class ModuleCardRequest(_message.Message):
    __slots__ = ("module_id", "path", "known_revision", "image")
    MODULE_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    module_id: str
    path: str
    known_revision: int
    image: str
    def __init__(self, module_id: _Optional[str] = ..., path: _Optional[str] = ..., known_revision: _Optional[int] = ..., image: _Optional[str] = ...) -> None: ...

class CardFunction(_message.Message):
    __slots__ = ("name", "signature", "path", "line", "is_public", "access", "marks", "worst_tier", "metrics_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    IS_PUBLIC_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    MARKS_FIELD_NUMBER: _ClassVar[int]
    WORST_TIER_FIELD_NUMBER: _ClassVar[int]
    METRICS_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    signature: str
    path: str
    line: int
    is_public: bool
    access: MemberAccess
    marks: _containers.RepeatedScalarFieldContainer[str]
    worst_tier: Tier
    metrics_text: str
    def __init__(self, name: _Optional[str] = ..., signature: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., is_public: _Optional[bool] = ..., access: _Optional[_Union[MemberAccess, str]] = ..., marks: _Optional[_Iterable[str]] = ..., worst_tier: _Optional[_Union[Tier, str]] = ..., metrics_text: _Optional[str] = ...) -> None: ...

class CardVariable(_message.Message):
    __slots__ = ("name", "type_text", "path", "line", "is_exported", "is_volatile", "size_text", "contexts_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    IS_EXPORTED_FIELD_NUMBER: _ClassVar[int]
    IS_VOLATILE_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    CONTEXTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    type_text: str
    path: str
    line: int
    is_exported: bool
    is_volatile: bool
    size_text: str
    contexts_text: str
    def __init__(self, name: _Optional[str] = ..., type_text: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., is_exported: _Optional[bool] = ..., is_volatile: _Optional[bool] = ..., size_text: _Optional[str] = ..., contexts_text: _Optional[str] = ...) -> None: ...

class TypeField(_message.Message):
    __slots__ = ("name", "type_text", "offset", "bytes", "offset_text", "size_text", "padding_after", "padding_text", "is_function_pointer", "access", "is_static", "bits_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_TEXT_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    OFFSET_TEXT_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PADDING_AFTER_FIELD_NUMBER: _ClassVar[int]
    PADDING_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_FUNCTION_POINTER_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    IS_STATIC_FIELD_NUMBER: _ClassVar[int]
    BITS_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    type_text: str
    offset: int
    bytes: int
    offset_text: str
    size_text: str
    padding_after: int
    padding_text: str
    is_function_pointer: bool
    access: MemberAccess
    is_static: bool
    bits_text: str
    def __init__(self, name: _Optional[str] = ..., type_text: _Optional[str] = ..., offset: _Optional[int] = ..., bytes: _Optional[int] = ..., offset_text: _Optional[str] = ..., size_text: _Optional[str] = ..., padding_after: _Optional[int] = ..., padding_text: _Optional[str] = ..., is_function_pointer: _Optional[bool] = ..., access: _Optional[_Union[MemberAccess, str]] = ..., is_static: _Optional[bool] = ..., bits_text: _Optional[str] = ...) -> None: ...

class TypeBase(_message.Message):
    __slots__ = ("type_id", "name", "access", "is_virtual")
    TYPE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    IS_VIRTUAL_FIELD_NUMBER: _ClassVar[int]
    type_id: str
    name: str
    access: MemberAccess
    is_virtual: bool
    def __init__(self, type_id: _Optional[str] = ..., name: _Optional[str] = ..., access: _Optional[_Union[MemberAccess, str]] = ..., is_virtual: _Optional[bool] = ...) -> None: ...

class TypeImplementer(_message.Message):
    __slots__ = ("name", "path", "line", "kind_text", "bindings", "module")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    BINDINGS_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    name: str
    path: str
    line: int
    kind_text: str
    bindings: _containers.RepeatedScalarFieldContainer[str]
    module: str
    def __init__(self, name: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., kind_text: _Optional[str] = ..., bindings: _Optional[_Iterable[str]] = ..., module: _Optional[str] = ...) -> None: ...

class CardType(_message.Message):
    __slots__ = ("type_id", "name", "kind", "kind_text", "path", "line", "is_opaque", "opaque_text", "bytes", "size_text", "padding_bytes", "layout_text", "fields", "methods", "methods_rule_text", "bases", "derived_ids", "implementers", "is_abstract", "has_vtable", "machine_ids", "pro_locked", "locked_text")
    TYPE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    IS_OPAQUE_FIELD_NUMBER: _ClassVar[int]
    OPAQUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    SIZE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PADDING_BYTES_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    METHODS_FIELD_NUMBER: _ClassVar[int]
    METHODS_RULE_TEXT_FIELD_NUMBER: _ClassVar[int]
    BASES_FIELD_NUMBER: _ClassVar[int]
    DERIVED_IDS_FIELD_NUMBER: _ClassVar[int]
    IMPLEMENTERS_FIELD_NUMBER: _ClassVar[int]
    IS_ABSTRACT_FIELD_NUMBER: _ClassVar[int]
    HAS_VTABLE_FIELD_NUMBER: _ClassVar[int]
    MACHINE_IDS_FIELD_NUMBER: _ClassVar[int]
    PRO_LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    type_id: str
    name: str
    kind: CardTypeKind
    kind_text: str
    path: str
    line: int
    is_opaque: bool
    opaque_text: str
    bytes: int
    size_text: str
    padding_bytes: int
    layout_text: str
    fields: _containers.RepeatedCompositeFieldContainer[TypeField]
    methods: _containers.RepeatedCompositeFieldContainer[CardFunction]
    methods_rule_text: str
    bases: _containers.RepeatedCompositeFieldContainer[TypeBase]
    derived_ids: _containers.RepeatedScalarFieldContainer[str]
    implementers: _containers.RepeatedCompositeFieldContainer[TypeImplementer]
    is_abstract: bool
    has_vtable: bool
    machine_ids: _containers.RepeatedScalarFieldContainer[str]
    pro_locked: bool
    locked_text: str
    def __init__(self, type_id: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[_Union[CardTypeKind, str]] = ..., kind_text: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., is_opaque: _Optional[bool] = ..., opaque_text: _Optional[str] = ..., bytes: _Optional[int] = ..., size_text: _Optional[str] = ..., padding_bytes: _Optional[int] = ..., layout_text: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[TypeField, _Mapping]]] = ..., methods: _Optional[_Iterable[_Union[CardFunction, _Mapping]]] = ..., methods_rule_text: _Optional[str] = ..., bases: _Optional[_Iterable[_Union[TypeBase, _Mapping]]] = ..., derived_ids: _Optional[_Iterable[str]] = ..., implementers: _Optional[_Iterable[_Union[TypeImplementer, _Mapping]]] = ..., is_abstract: _Optional[bool] = ..., has_vtable: _Optional[bool] = ..., machine_ids: _Optional[_Iterable[str]] = ..., pro_locked: _Optional[bool] = ..., locked_text: _Optional[str] = ...) -> None: ...

class ModuleCard(_message.Message):
    __slots__ = ("revision", "unchanged", "progress", "module_id", "title", "files", "layer", "interface", "private_functions", "exported", "private_variables", "types", "encapsulation_text", "language_text", "pro_locked", "locked_text", "note")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    MODULE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    LAYER_FIELD_NUMBER: _ClassVar[int]
    INTERFACE_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    EXPORTED_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_VARIABLES_FIELD_NUMBER: _ClassVar[int]
    TYPES_FIELD_NUMBER: _ClassVar[int]
    ENCAPSULATION_TEXT_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PRO_LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    progress: IndexProgress
    module_id: str
    title: str
    files: _containers.RepeatedScalarFieldContainer[str]
    layer: str
    interface: _containers.RepeatedCompositeFieldContainer[CardFunction]
    private_functions: _containers.RepeatedCompositeFieldContainer[CardFunction]
    exported: _containers.RepeatedCompositeFieldContainer[CardVariable]
    private_variables: _containers.RepeatedCompositeFieldContainer[CardVariable]
    types: _containers.RepeatedCompositeFieldContainer[CardType]
    encapsulation_text: str
    language_text: str
    pro_locked: bool
    locked_text: str
    note: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., progress: _Optional[_Union[IndexProgress, _Mapping]] = ..., module_id: _Optional[str] = ..., title: _Optional[str] = ..., files: _Optional[_Iterable[str]] = ..., layer: _Optional[str] = ..., interface: _Optional[_Iterable[_Union[CardFunction, _Mapping]]] = ..., private_functions: _Optional[_Iterable[_Union[CardFunction, _Mapping]]] = ..., exported: _Optional[_Iterable[_Union[CardVariable, _Mapping]]] = ..., private_variables: _Optional[_Iterable[_Union[CardVariable, _Mapping]]] = ..., types: _Optional[_Iterable[_Union[CardType, _Mapping]]] = ..., encapsulation_text: _Optional[str] = ..., language_text: _Optional[str] = ..., pro_locked: _Optional[bool] = ..., locked_text: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class FindingList(_message.Message):
    __slots__ = ("revision", "unchanged", "findings", "complete", "note", "fixed")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    COMPLETE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    FIXED_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    findings: _containers.RepeatedCompositeFieldContainer[ArchitectureFinding]
    complete: bool
    note: str
    fixed: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., findings: _Optional[_Iterable[_Union[ArchitectureFinding, _Mapping]]] = ..., complete: _Optional[bool] = ..., note: _Optional[str] = ..., fixed: _Optional[_Iterable[str]] = ...) -> None: ...

class PlacesRequest(_message.Message):
    __slots__ = ("edge_id", "kinds", "image")
    EDGE_ID_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    edge_id: str
    kinds: _containers.RepeatedScalarFieldContainer[str]
    image: str
    def __init__(self, edge_id: _Optional[str] = ..., kinds: _Optional[_Iterable[str]] = ..., image: _Optional[str] = ...) -> None: ...

class PlaceList(_message.Message):
    __slots__ = ("places",)
    PLACES_FIELD_NUMBER: _ClassVar[int]
    places: _containers.RepeatedCompositeFieldContainer[CodePlace]
    def __init__(self, places: _Optional[_Iterable[_Union[CodePlace, _Mapping]]] = ...) -> None: ...

class LayerRuleView(_message.Message):
    __slots__ = ("name", "folders", "patterns", "may_skip", "modules", "deny_includes", "deny_symbols")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FOLDERS_FIELD_NUMBER: _ClassVar[int]
    PATTERNS_FIELD_NUMBER: _ClassVar[int]
    MAY_SKIP_FIELD_NUMBER: _ClassVar[int]
    MODULES_FIELD_NUMBER: _ClassVar[int]
    DENY_INCLUDES_FIELD_NUMBER: _ClassVar[int]
    DENY_SYMBOLS_FIELD_NUMBER: _ClassVar[int]
    name: str
    folders: _containers.RepeatedScalarFieldContainer[str]
    patterns: _containers.RepeatedScalarFieldContainer[str]
    may_skip: bool
    modules: int
    deny_includes: _containers.RepeatedScalarFieldContainer[str]
    deny_symbols: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, name: _Optional[str] = ..., folders: _Optional[_Iterable[str]] = ..., patterns: _Optional[_Iterable[str]] = ..., may_skip: _Optional[bool] = ..., modules: _Optional[int] = ..., deny_includes: _Optional[_Iterable[str]] = ..., deny_symbols: _Optional[_Iterable[str]] = ...) -> None: ...

class DependencyRuleView(_message.Message):
    __slots__ = ("user", "used", "reason")
    USER_FIELD_NUMBER: _ClassVar[int]
    USED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    user: str
    used: str
    reason: str
    def __init__(self, user: _Optional[str] = ..., used: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CallerRuleView(_message.Message):
    __slots__ = ("functions", "only_from", "reason")
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    ONLY_FROM_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    functions: _containers.RepeatedScalarFieldContainer[str]
    only_from: _containers.RepeatedScalarFieldContainer[str]
    reason: str
    def __init__(self, functions: _Optional[_Iterable[str]] = ..., only_from: _Optional[_Iterable[str]] = ..., reason: _Optional[str] = ...) -> None: ...

class ArchitectureRulesView(_message.Message):
    __slots__ = ("revision", "path", "is_proposed", "problem", "layers", "exceptions", "prohibitions", "callers", "notes")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    IS_PROPOSED_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_FIELD_NUMBER: _ClassVar[int]
    LAYERS_FIELD_NUMBER: _ClassVar[int]
    EXCEPTIONS_FIELD_NUMBER: _ClassVar[int]
    PROHIBITIONS_FIELD_NUMBER: _ClassVar[int]
    CALLERS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    revision: str
    path: str
    is_proposed: bool
    problem: str
    layers: _containers.RepeatedCompositeFieldContainer[LayerRuleView]
    exceptions: _containers.RepeatedCompositeFieldContainer[DependencyRuleView]
    prohibitions: _containers.RepeatedCompositeFieldContainer[DependencyRuleView]
    callers: _containers.RepeatedCompositeFieldContainer[CallerRuleView]
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, revision: _Optional[str] = ..., path: _Optional[str] = ..., is_proposed: _Optional[bool] = ..., problem: _Optional[str] = ..., layers: _Optional[_Iterable[_Union[LayerRuleView, _Mapping]]] = ..., exceptions: _Optional[_Iterable[_Union[DependencyRuleView, _Mapping]]] = ..., prohibitions: _Optional[_Iterable[_Union[DependencyRuleView, _Mapping]]] = ..., callers: _Optional[_Iterable[_Union[CallerRuleView, _Mapping]]] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class RuleChange(_message.Message):
    __slots__ = ("operation", "layer", "name", "position", "folder", "pattern", "may_skip", "user", "used", "reason", "folders", "patterns", "deny_includes", "deny_symbols")
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    LAYER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    FOLDER_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    MAY_SKIP_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    USED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    FOLDERS_FIELD_NUMBER: _ClassVar[int]
    PATTERNS_FIELD_NUMBER: _ClassVar[int]
    DENY_INCLUDES_FIELD_NUMBER: _ClassVar[int]
    DENY_SYMBOLS_FIELD_NUMBER: _ClassVar[int]
    operation: str
    layer: str
    name: str
    position: int
    folder: str
    pattern: str
    may_skip: bool
    user: str
    used: str
    reason: str
    folders: _containers.RepeatedScalarFieldContainer[str]
    patterns: _containers.RepeatedScalarFieldContainer[str]
    deny_includes: _containers.RepeatedScalarFieldContainer[str]
    deny_symbols: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, operation: _Optional[str] = ..., layer: _Optional[str] = ..., name: _Optional[str] = ..., position: _Optional[int] = ..., folder: _Optional[str] = ..., pattern: _Optional[str] = ..., may_skip: _Optional[bool] = ..., user: _Optional[str] = ..., used: _Optional[str] = ..., reason: _Optional[str] = ..., folders: _Optional[_Iterable[str]] = ..., patterns: _Optional[_Iterable[str]] = ..., deny_includes: _Optional[_Iterable[str]] = ..., deny_symbols: _Optional[_Iterable[str]] = ...) -> None: ...

class RuleChangeRequest(_message.Message):
    __slots__ = ("change", "base_revision", "dry_run", "image")
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    BASE_REVISION_FIELD_NUMBER: _ClassVar[int]
    DRY_RUN_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    change: RuleChange
    base_revision: str
    dry_run: bool
    image: str
    def __init__(self, change: _Optional[_Union[RuleChange, _Mapping]] = ..., base_revision: _Optional[str] = ..., dry_run: _Optional[bool] = ..., image: _Optional[str] = ...) -> None: ...

class RuleChangeReply(_message.Message):
    __slots__ = ("revision", "inverse", "effect")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    INVERSE_FIELD_NUMBER: _ClassVar[int]
    EFFECT_FIELD_NUMBER: _ClassVar[int]
    revision: str
    inverse: RuleChange
    effect: str
    def __init__(self, revision: _Optional[str] = ..., inverse: _Optional[_Union[RuleChange, _Mapping]] = ..., effect: _Optional[str] = ...) -> None: ...

class AcceptFindingsRequest(_message.Message):
    __slots__ = ("keys", "note", "every", "image")
    KEYS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    EVERY_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    keys: _containers.RepeatedScalarFieldContainer[str]
    note: str
    every: bool
    image: str
    def __init__(self, keys: _Optional[_Iterable[str]] = ..., note: _Optional[str] = ..., every: _Optional[bool] = ..., image: _Optional[str] = ...) -> None: ...

class MachineSummary(_message.Message):
    __slots__ = ("machine_id", "name", "kind_text", "module", "states", "transitions", "display_name", "carrier_text", "naming_text", "parent_ids", "depth", "nesting_note", "parent_text", "nesting")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    STATES_FIELD_NUMBER: _ClassVar[int]
    TRANSITIONS_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    CARRIER_TEXT_FIELD_NUMBER: _ClassVar[int]
    NAMING_TEXT_FIELD_NUMBER: _ClassVar[int]
    PARENT_IDS_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    NESTING_NOTE_FIELD_NUMBER: _ClassVar[int]
    PARENT_TEXT_FIELD_NUMBER: _ClassVar[int]
    NESTING_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    name: str
    kind_text: str
    module: str
    states: int
    transitions: int
    display_name: str
    carrier_text: str
    naming_text: str
    parent_ids: _containers.RepeatedScalarFieldContainer[str]
    depth: int
    nesting_note: str
    parent_text: str
    nesting: NestingKind
    def __init__(self, machine_id: _Optional[str] = ..., name: _Optional[str] = ..., kind_text: _Optional[str] = ..., module: _Optional[str] = ..., states: _Optional[int] = ..., transitions: _Optional[int] = ..., display_name: _Optional[str] = ..., carrier_text: _Optional[str] = ..., naming_text: _Optional[str] = ..., parent_ids: _Optional[_Iterable[str]] = ..., depth: _Optional[int] = ..., nesting_note: _Optional[str] = ..., parent_text: _Optional[str] = ..., nesting: _Optional[_Union[NestingKind, str]] = ...) -> None: ...

class InnerEntry(_message.Message):
    __slots__ = ("machine_id", "kind", "state", "text", "count", "parent_state", "transition_id", "label")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    PARENT_STATE_FIELD_NUMBER: _ClassVar[int]
    TRANSITION_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    kind: InnerEntryKind
    state: str
    text: str
    count: int
    parent_state: str
    transition_id: str
    label: str
    def __init__(self, machine_id: _Optional[str] = ..., kind: _Optional[_Union[InnerEntryKind, str]] = ..., state: _Optional[str] = ..., text: _Optional[str] = ..., count: _Optional[int] = ..., parent_state: _Optional[str] = ..., transition_id: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class Submachine(_message.Message):
    __slots__ = ("machine_id", "name", "via_text", "path", "line", "current_text", "kind")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VIA_TEXT_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    CURRENT_TEXT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    name: str
    via_text: str
    path: str
    line: int
    current_text: str
    kind: NestingKind
    def __init__(self, machine_id: _Optional[str] = ..., name: _Optional[str] = ..., via_text: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., current_text: _Optional[str] = ..., kind: _Optional[_Union[NestingKind, str]] = ...) -> None: ...

class MachineParent(_message.Message):
    __slots__ = ("machine_id", "name", "states", "via_text")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATES_FIELD_NUMBER: _ClassVar[int]
    VIA_TEXT_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    name: str
    states: _containers.RepeatedScalarFieldContainer[str]
    via_text: str
    def __init__(self, machine_id: _Optional[str] = ..., name: _Optional[str] = ..., states: _Optional[_Iterable[str]] = ..., via_text: _Optional[str] = ...) -> None: ...

class StateMachineList(_message.Message):
    __slots__ = ("machines",)
    MACHINES_FIELD_NUMBER: _ClassVar[int]
    machines: _containers.RepeatedCompositeFieldContainer[MachineSummary]
    def __init__(self, machines: _Optional[_Iterable[_Union[MachineSummary, _Mapping]]] = ...) -> None: ...

class StateMachineChoice(_message.Message):
    __slots__ = ("machine_id", "image")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    image: str
    def __init__(self, machine_id: _Optional[str] = ..., image: _Optional[str] = ...) -> None: ...

class MachineState(_message.Message):
    __slots__ = ("name", "is_initial", "reached", "dwell_text", "is_current", "value", "path", "line", "do_calls", "submachines", "held", "held_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    IS_INITIAL_FIELD_NUMBER: _ClassVar[int]
    REACHED_FIELD_NUMBER: _ClassVar[int]
    DWELL_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_CURRENT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    DO_CALLS_FIELD_NUMBER: _ClassVar[int]
    SUBMACHINES_FIELD_NUMBER: _ClassVar[int]
    HELD_FIELD_NUMBER: _ClassVar[int]
    HELD_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    is_initial: bool
    reached: bool
    dwell_text: str
    is_current: bool
    value: str
    path: str
    line: int
    do_calls: _containers.RepeatedScalarFieldContainer[str]
    submachines: _containers.RepeatedCompositeFieldContainer[Submachine]
    held: bool
    held_text: str
    def __init__(self, name: _Optional[str] = ..., is_initial: _Optional[bool] = ..., reached: _Optional[bool] = ..., dwell_text: _Optional[str] = ..., is_current: _Optional[bool] = ..., value: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., do_calls: _Optional[_Iterable[str]] = ..., submachines: _Optional[_Iterable[_Union[Submachine, _Mapping]]] = ..., held: _Optional[bool] = ..., held_text: _Optional[str] = ...) -> None: ...

class MachineChoice(_message.Message):
    __slots__ = ("choice_id", "state", "path", "line", "stay_text")
    CHOICE_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    STAY_TEXT_FIELD_NUMBER: _ClassVar[int]
    choice_id: str
    state: str
    path: str
    line: int
    stay_text: str
    def __init__(self, choice_id: _Optional[str] = ..., state: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., stay_text: _Optional[str] = ...) -> None: ...

class MachineTransition(_message.Message):
    __slots__ = ("source", "target", "condition", "path", "line", "function", "note", "count", "observed_only", "count_shared", "origin", "transition_id", "guard_text", "effect_text", "guard_note", "choice_id", "branch_order", "is_else", "order_text", "evidence", "inner_entries")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_ONLY_FIELD_NUMBER: _ClassVar[int]
    COUNT_SHARED_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    TRANSITION_ID_FIELD_NUMBER: _ClassVar[int]
    GUARD_TEXT_FIELD_NUMBER: _ClassVar[int]
    EFFECT_TEXT_FIELD_NUMBER: _ClassVar[int]
    GUARD_NOTE_FIELD_NUMBER: _ClassVar[int]
    CHOICE_ID_FIELD_NUMBER: _ClassVar[int]
    BRANCH_ORDER_FIELD_NUMBER: _ClassVar[int]
    IS_ELSE_FIELD_NUMBER: _ClassVar[int]
    ORDER_TEXT_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    INNER_ENTRIES_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    condition: str
    path: str
    line: int
    function: str
    note: str
    count: int
    observed_only: bool
    count_shared: bool
    origin: TransitionOrigin
    transition_id: str
    guard_text: str
    effect_text: str
    guard_note: str
    choice_id: str
    branch_order: int
    is_else: bool
    order_text: str
    evidence: TransitionEvidence
    inner_entries: _containers.RepeatedCompositeFieldContainer[InnerEntry]
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ..., condition: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., function: _Optional[str] = ..., note: _Optional[str] = ..., count: _Optional[int] = ..., observed_only: _Optional[bool] = ..., count_shared: _Optional[bool] = ..., origin: _Optional[_Union[TransitionOrigin, str]] = ..., transition_id: _Optional[str] = ..., guard_text: _Optional[str] = ..., effect_text: _Optional[str] = ..., guard_note: _Optional[str] = ..., choice_id: _Optional[str] = ..., branch_order: _Optional[int] = ..., is_else: _Optional[bool] = ..., order_text: _Optional[str] = ..., evidence: _Optional[_Union[TransitionEvidence, str]] = ..., inner_entries: _Optional[_Iterable[_Union[InnerEntry, _Mapping]]] = ...) -> None: ...

class FirmwareStateMachine(_message.Message):
    __slots__ = ("machine_id", "name", "kind_text", "where_text", "path", "line", "states", "initial_note", "transitions", "found", "observed", "observation_text", "coverage_text", "instance", "display_name", "carrier_text", "naming_text", "instance_choices", "is_field", "initial_text", "choices", "parents", "nesting_note", "entries", "nesting", "held_while_text", "follow_note")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    WHERE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    STATES_FIELD_NUMBER: _ClassVar[int]
    INITIAL_NOTE_FIELD_NUMBER: _ClassVar[int]
    TRANSITIONS_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_FIELD_NUMBER: _ClassVar[int]
    OBSERVATION_TEXT_FIELD_NUMBER: _ClassVar[int]
    COVERAGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    CARRIER_TEXT_FIELD_NUMBER: _ClassVar[int]
    NAMING_TEXT_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_CHOICES_FIELD_NUMBER: _ClassVar[int]
    IS_FIELD_FIELD_NUMBER: _ClassVar[int]
    INITIAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    PARENTS_FIELD_NUMBER: _ClassVar[int]
    NESTING_NOTE_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    NESTING_FIELD_NUMBER: _ClassVar[int]
    HELD_WHILE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_NOTE_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    name: str
    kind_text: str
    where_text: str
    path: str
    line: int
    states: _containers.RepeatedCompositeFieldContainer[MachineState]
    initial_note: str
    transitions: _containers.RepeatedCompositeFieldContainer[MachineTransition]
    found: bool
    observed: bool
    observation_text: str
    coverage_text: str
    instance: str
    display_name: str
    carrier_text: str
    naming_text: str
    instance_choices: _containers.RepeatedScalarFieldContainer[str]
    is_field: bool
    initial_text: str
    choices: _containers.RepeatedCompositeFieldContainer[MachineChoice]
    parents: _containers.RepeatedCompositeFieldContainer[MachineParent]
    nesting_note: str
    entries: _containers.RepeatedCompositeFieldContainer[InnerEntry]
    nesting: NestingKind
    held_while_text: str
    follow_note: str
    def __init__(self, machine_id: _Optional[str] = ..., name: _Optional[str] = ..., kind_text: _Optional[str] = ..., where_text: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., states: _Optional[_Iterable[_Union[MachineState, _Mapping]]] = ..., initial_note: _Optional[str] = ..., transitions: _Optional[_Iterable[_Union[MachineTransition, _Mapping]]] = ..., found: _Optional[bool] = ..., observed: _Optional[bool] = ..., observation_text: _Optional[str] = ..., coverage_text: _Optional[str] = ..., instance: _Optional[str] = ..., display_name: _Optional[str] = ..., carrier_text: _Optional[str] = ..., naming_text: _Optional[str] = ..., instance_choices: _Optional[_Iterable[str]] = ..., is_field: _Optional[bool] = ..., initial_text: _Optional[str] = ..., choices: _Optional[_Iterable[_Union[MachineChoice, _Mapping]]] = ..., parents: _Optional[_Iterable[_Union[MachineParent, _Mapping]]] = ..., nesting_note: _Optional[str] = ..., entries: _Optional[_Iterable[_Union[InnerEntry, _Mapping]]] = ..., nesting: _Optional[_Union[NestingKind, str]] = ..., held_while_text: _Optional[str] = ..., follow_note: _Optional[str] = ...) -> None: ...

class MachineFollowRequest(_message.Message):
    __slots__ = ("machine_id", "variable_path", "follow", "with_parent")
    MACHINE_ID_FIELD_NUMBER: _ClassVar[int]
    VARIABLE_PATH_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_FIELD_NUMBER: _ClassVar[int]
    WITH_PARENT_FIELD_NUMBER: _ClassVar[int]
    machine_id: str
    variable_path: str
    follow: bool
    with_parent: bool
    def __init__(self, machine_id: _Optional[str] = ..., variable_path: _Optional[str] = ..., follow: _Optional[bool] = ..., with_parent: _Optional[bool] = ...) -> None: ...

class CallTreeRequest(_message.Message):
    __slots__ = ("function", "depth", "grouping", "image")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    GROUPING_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    function: str
    depth: int
    grouping: LifelineGrouping
    image: str
    def __init__(self, function: _Optional[str] = ..., depth: _Optional[int] = ..., grouping: _Optional[_Union[LifelineGrouping, str]] = ..., image: _Optional[str] = ...) -> None: ...

class SequenceLifeline(_message.Message):
    __slots__ = ("lifeline_id", "name", "caption", "kind", "stereotype")
    LIFELINE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STEREOTYPE_FIELD_NUMBER: _ClassVar[int]
    lifeline_id: str
    name: str
    caption: str
    kind: LifelineKind
    stereotype: str
    def __init__(self, lifeline_id: _Optional[str] = ..., name: _Optional[str] = ..., caption: _Optional[str] = ..., kind: _Optional[_Union[LifelineKind, str]] = ..., stereotype: _Optional[str] = ...) -> None: ...

class SequenceFragment(_message.Message):
    __slots__ = ("fragment_id", "kind", "parent_id", "guards", "path", "line")
    FRAGMENT_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    GUARDS_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    fragment_id: str
    kind: FragmentKind
    parent_id: str
    guards: _containers.RepeatedScalarFieldContainer[str]
    path: str
    line: int
    def __init__(self, fragment_id: _Optional[str] = ..., kind: _Optional[_Union[FragmentKind, str]] = ..., parent_id: _Optional[str] = ..., guards: _Optional[_Iterable[str]] = ..., path: _Optional[str] = ..., line: _Optional[int] = ...) -> None: ...

class FragmentOperand(_message.Message):
    __slots__ = ("fragment_id", "operand")
    FRAGMENT_ID_FIELD_NUMBER: _ClassVar[int]
    OPERAND_FIELD_NUMBER: _ClassVar[int]
    fragment_id: str
    operand: int
    def __init__(self, fragment_id: _Optional[str] = ..., operand: _Optional[int] = ...) -> None: ...

class SequenceMessage(_message.Message):
    __slots__ = ("order", "from_lifeline", "to_lifeline", "label", "kind", "depth", "path", "line", "fragments", "cut")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    FROM_LIFELINE_FIELD_NUMBER: _ClassVar[int]
    TO_LIFELINE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    FRAGMENTS_FIELD_NUMBER: _ClassVar[int]
    CUT_FIELD_NUMBER: _ClassVar[int]
    order: int
    from_lifeline: str
    to_lifeline: str
    label: str
    kind: MessageKind
    depth: int
    path: str
    line: int
    fragments: _containers.RepeatedCompositeFieldContainer[FragmentOperand]
    cut: bool
    def __init__(self, order: _Optional[int] = ..., from_lifeline: _Optional[str] = ..., to_lifeline: _Optional[str] = ..., label: _Optional[str] = ..., kind: _Optional[_Union[MessageKind, str]] = ..., depth: _Optional[int] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., fragments: _Optional[_Iterable[_Union[FragmentOperand, _Mapping]]] = ..., cut: _Optional[bool] = ...) -> None: ...

class CallTree(_message.Message):
    __slots__ = ("function", "found", "functions", "lifelines", "messages", "fragments", "banner_text")
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    FUNCTIONS_FIELD_NUMBER: _ClassVar[int]
    LIFELINES_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    FRAGMENTS_FIELD_NUMBER: _ClassVar[int]
    BANNER_TEXT_FIELD_NUMBER: _ClassVar[int]
    function: str
    found: bool
    functions: _containers.RepeatedScalarFieldContainer[str]
    lifelines: _containers.RepeatedCompositeFieldContainer[SequenceLifeline]
    messages: _containers.RepeatedCompositeFieldContainer[SequenceMessage]
    fragments: _containers.RepeatedCompositeFieldContainer[SequenceFragment]
    banner_text: str
    def __init__(self, function: _Optional[str] = ..., found: _Optional[bool] = ..., functions: _Optional[_Iterable[str]] = ..., lifelines: _Optional[_Iterable[_Union[SequenceLifeline, _Mapping]]] = ..., messages: _Optional[_Iterable[_Union[SequenceMessage, _Mapping]]] = ..., fragments: _Optional[_Iterable[_Union[SequenceFragment, _Mapping]]] = ..., banner_text: _Optional[str] = ...) -> None: ...

class SequenceFollowRequest(_message.Message):
    __slots__ = ("follow", "lifeline_ids", "grouping")
    FOLLOW_FIELD_NUMBER: _ClassVar[int]
    LIFELINE_IDS_FIELD_NUMBER: _ClassVar[int]
    GROUPING_FIELD_NUMBER: _ClassVar[int]
    follow: bool
    lifeline_ids: _containers.RepeatedScalarFieldContainer[str]
    grouping: LifelineGrouping
    def __init__(self, follow: _Optional[bool] = ..., lifeline_ids: _Optional[_Iterable[str]] = ..., grouping: _Optional[_Union[LifelineGrouping, str]] = ...) -> None: ...

class SequenceRequest(_message.Message):
    __slots__ = ("from_us", "to_us")
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    from_us: int
    to_us: int
    def __init__(self, from_us: _Optional[int] = ..., to_us: _Optional[int] = ...) -> None: ...

class SequencePass(_message.Message):
    __slots__ = ("sim_us", "header_text", "repeats", "messages")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    HEADER_TEXT_FIELD_NUMBER: _ClassVar[int]
    REPEATS_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    header_text: str
    repeats: int
    messages: _containers.RepeatedCompositeFieldContainer[SequenceMessage]
    def __init__(self, sim_us: _Optional[int] = ..., header_text: _Optional[str] = ..., repeats: _Optional[int] = ..., messages: _Optional[_Iterable[_Union[SequenceMessage, _Mapping]]] = ...) -> None: ...

class RecordedSequence(_message.Message):
    __slots__ = ("recording", "recorded", "choices", "lifelines", "passes", "from_us", "to_us", "range_text", "recording_text", "state_text", "banner_text", "message_count")
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    LIFELINES_FIELD_NUMBER: _ClassVar[int]
    PASSES_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    RANGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    RECORDING_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    BANNER_TEXT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    recording: bool
    recorded: _containers.RepeatedScalarFieldContainer[str]
    choices: _containers.RepeatedCompositeFieldContainer[SequenceLifeline]
    lifelines: _containers.RepeatedCompositeFieldContainer[SequenceLifeline]
    passes: _containers.RepeatedCompositeFieldContainer[SequencePass]
    from_us: int
    to_us: int
    range_text: str
    recording_text: str
    state_text: str
    banner_text: str
    message_count: int
    def __init__(self, recording: _Optional[bool] = ..., recorded: _Optional[_Iterable[str]] = ..., choices: _Optional[_Iterable[_Union[SequenceLifeline, _Mapping]]] = ..., lifelines: _Optional[_Iterable[_Union[SequenceLifeline, _Mapping]]] = ..., passes: _Optional[_Iterable[_Union[SequencePass, _Mapping]]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., range_text: _Optional[str] = ..., recording_text: _Optional[str] = ..., state_text: _Optional[str] = ..., banner_text: _Optional[str] = ..., message_count: _Optional[int] = ...) -> None: ...

class InterruptRaise(_message.Message):
    __slots__ = ("source_id", "when")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    source_id: int
    when: When
    def __init__(self, source_id: _Optional[int] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class EventRecordingChoice(_message.Message):
    __slots__ = ("name", "mode")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    name: str
    mode: EventRecordingMode
    def __init__(self, name: _Optional[str] = ..., mode: _Optional[_Union[EventRecordingMode, str]] = ...) -> None: ...

class EventRecordingRequest(_message.Message):
    __slots__ = ("sources", "channels", "interrupt_ring", "dma_ring", "at_least", "holder")
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_RING_FIELD_NUMBER: _ClassVar[int]
    DMA_RING_FIELD_NUMBER: _ClassVar[int]
    AT_LEAST_FIELD_NUMBER: _ClassVar[int]
    HOLDER_FIELD_NUMBER: _ClassVar[int]
    sources: _containers.RepeatedCompositeFieldContainer[EventRecordingChoice]
    channels: _containers.RepeatedCompositeFieldContainer[EventRecordingChoice]
    interrupt_ring: int
    dma_ring: int
    at_least: bool
    holder: str
    def __init__(self, sources: _Optional[_Iterable[_Union[EventRecordingChoice, _Mapping]]] = ..., channels: _Optional[_Iterable[_Union[EventRecordingChoice, _Mapping]]] = ..., interrupt_ring: _Optional[int] = ..., dma_ring: _Optional[int] = ..., at_least: _Optional[bool] = ..., holder: _Optional[str] = ...) -> None: ...

class InterruptSourceView(_message.Message):
    __slots__ = ("source_id", "name", "kind_text", "line", "priority", "enabled", "pending", "handler", "raised", "handled", "lost", "latency_max_us", "latency_text", "duration_max_us", "duration_text", "host_text", "period_us", "is_raisable", "raised_by_race", "state_text", "latency_mean_us", "duration_mean_us", "rate_hz", "rate_text", "period_min_us", "period_max_us", "period_text", "host_max_ns", "host_column_text", "load_permille", "load_text", "priority_text", "handler_place")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    HANDLER_FIELD_NUMBER: _ClassVar[int]
    RAISED_FIELD_NUMBER: _ClassVar[int]
    HANDLED_FIELD_NUMBER: _ClassVar[int]
    LOST_FIELD_NUMBER: _ClassVar[int]
    LATENCY_MAX_US_FIELD_NUMBER: _ClassVar[int]
    LATENCY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DURATION_MAX_US_FIELD_NUMBER: _ClassVar[int]
    DURATION_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_TEXT_FIELD_NUMBER: _ClassVar[int]
    PERIOD_US_FIELD_NUMBER: _ClassVar[int]
    IS_RAISABLE_FIELD_NUMBER: _ClassVar[int]
    RAISED_BY_RACE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LATENCY_MEAN_US_FIELD_NUMBER: _ClassVar[int]
    DURATION_MEAN_US_FIELD_NUMBER: _ClassVar[int]
    RATE_HZ_FIELD_NUMBER: _ClassVar[int]
    RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PERIOD_MIN_US_FIELD_NUMBER: _ClassVar[int]
    PERIOD_MAX_US_FIELD_NUMBER: _ClassVar[int]
    PERIOD_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_MAX_NS_FIELD_NUMBER: _ClassVar[int]
    HOST_COLUMN_TEXT_FIELD_NUMBER: _ClassVar[int]
    LOAD_PERMILLE_FIELD_NUMBER: _ClassVar[int]
    LOAD_TEXT_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_TEXT_FIELD_NUMBER: _ClassVar[int]
    HANDLER_PLACE_FIELD_NUMBER: _ClassVar[int]
    source_id: int
    name: str
    kind_text: str
    line: int
    priority: int
    enabled: bool
    pending: bool
    handler: str
    raised: int
    handled: int
    lost: int
    latency_max_us: int
    latency_text: str
    duration_max_us: int
    duration_text: str
    host_text: str
    period_us: int
    is_raisable: bool
    raised_by_race: int
    state_text: str
    latency_mean_us: int
    duration_mean_us: int
    rate_hz: float
    rate_text: str
    period_min_us: int
    period_max_us: int
    period_text: str
    host_max_ns: int
    host_column_text: str
    load_permille: int
    load_text: str
    priority_text: str
    handler_place: CodePlace
    def __init__(self, source_id: _Optional[int] = ..., name: _Optional[str] = ..., kind_text: _Optional[str] = ..., line: _Optional[int] = ..., priority: _Optional[int] = ..., enabled: _Optional[bool] = ..., pending: _Optional[bool] = ..., handler: _Optional[str] = ..., raised: _Optional[int] = ..., handled: _Optional[int] = ..., lost: _Optional[int] = ..., latency_max_us: _Optional[int] = ..., latency_text: _Optional[str] = ..., duration_max_us: _Optional[int] = ..., duration_text: _Optional[str] = ..., host_text: _Optional[str] = ..., period_us: _Optional[int] = ..., is_raisable: _Optional[bool] = ..., raised_by_race: _Optional[int] = ..., state_text: _Optional[str] = ..., latency_mean_us: _Optional[int] = ..., duration_mean_us: _Optional[int] = ..., rate_hz: _Optional[float] = ..., rate_text: _Optional[str] = ..., period_min_us: _Optional[int] = ..., period_max_us: _Optional[int] = ..., period_text: _Optional[str] = ..., host_max_ns: _Optional[int] = ..., host_column_text: _Optional[str] = ..., load_permille: _Optional[int] = ..., load_text: _Optional[str] = ..., priority_text: _Optional[str] = ..., handler_place: _Optional[_Union[CodePlace, _Mapping]] = ...) -> None: ...

class InterruptLockView(_message.Message):
    __slots__ = ("disabled_now", "sections", "longest_us", "longest_text", "longest_at_us", "longest_place", "total_us", "share_text", "limit_us", "limit_text", "state_text", "held_back")
    DISABLED_NOW_FIELD_NUMBER: _ClassVar[int]
    SECTIONS_FIELD_NUMBER: _ClassVar[int]
    LONGEST_US_FIELD_NUMBER: _ClassVar[int]
    LONGEST_TEXT_FIELD_NUMBER: _ClassVar[int]
    LONGEST_AT_US_FIELD_NUMBER: _ClassVar[int]
    LONGEST_PLACE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_US_FIELD_NUMBER: _ClassVar[int]
    SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LIMIT_US_FIELD_NUMBER: _ClassVar[int]
    LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    HELD_BACK_FIELD_NUMBER: _ClassVar[int]
    disabled_now: bool
    sections: int
    longest_us: int
    longest_text: str
    longest_at_us: int
    longest_place: CodePlace
    total_us: int
    share_text: str
    limit_us: int
    limit_text: str
    state_text: str
    held_back: int
    def __init__(self, disabled_now: _Optional[bool] = ..., sections: _Optional[int] = ..., longest_us: _Optional[int] = ..., longest_text: _Optional[str] = ..., longest_at_us: _Optional[int] = ..., longest_place: _Optional[_Union[CodePlace, _Mapping]] = ..., total_us: _Optional[int] = ..., share_text: _Optional[str] = ..., limit_us: _Optional[int] = ..., limit_text: _Optional[str] = ..., state_text: _Optional[str] = ..., held_back: _Optional[int] = ...) -> None: ...

class InterruptReport(_message.Message):
    __slots__ = ("sources", "lock", "points_text", "note", "installed", "loads", "load_window_text", "target_time", "duration_note")
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    LOCK_FIELD_NUMBER: _ClassVar[int]
    POINTS_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    LOADS_FIELD_NUMBER: _ClassVar[int]
    LOAD_WINDOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    TARGET_TIME_FIELD_NUMBER: _ClassVar[int]
    DURATION_NOTE_FIELD_NUMBER: _ClassVar[int]
    sources: _containers.RepeatedCompositeFieldContainer[InterruptSourceView]
    lock: InterruptLockView
    points_text: str
    note: str
    installed: bool
    loads: _containers.RepeatedCompositeFieldContainer[ContextLoadView]
    load_window_text: str
    target_time: bool
    duration_note: str
    def __init__(self, sources: _Optional[_Iterable[_Union[InterruptSourceView, _Mapping]]] = ..., lock: _Optional[_Union[InterruptLockView, _Mapping]] = ..., points_text: _Optional[str] = ..., note: _Optional[str] = ..., installed: _Optional[bool] = ..., loads: _Optional[_Iterable[_Union[ContextLoadView, _Mapping]]] = ..., load_window_text: _Optional[str] = ..., target_time: _Optional[bool] = ..., duration_note: _Optional[str] = ...) -> None: ...

class ContextLoadView(_message.Message):
    __slots__ = ("context", "name", "load_permille", "load_text", "cycles")
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    LOAD_PERMILLE_FIELD_NUMBER: _ClassVar[int]
    LOAD_TEXT_FIELD_NUMBER: _ClassVar[int]
    CYCLES_FIELD_NUMBER: _ClassVar[int]
    context: str
    name: str
    load_permille: int
    load_text: str
    cycles: int
    def __init__(self, context: _Optional[str] = ..., name: _Optional[str] = ..., load_permille: _Optional[int] = ..., load_text: _Optional[str] = ..., cycles: _Optional[int] = ...) -> None: ...

class DmaChannelView(_message.Message):
    __slots__ = ("dma_id", "name", "peripheral_text", "direction", "mode", "running", "buffer_name", "buffer_address", "buffer_bytes", "length", "width", "position", "announced", "laps", "elements", "overruns", "unclaimed", "guard", "guard_text", "neighbour_traps", "neighbours", "state_text")
    DMA_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PERIPHERAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    RUNNING_FIELD_NUMBER: _ClassVar[int]
    BUFFER_NAME_FIELD_NUMBER: _ClassVar[int]
    BUFFER_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    BUFFER_BYTES_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ANNOUNCED_FIELD_NUMBER: _ClassVar[int]
    LAPS_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    OVERRUNS_FIELD_NUMBER: _ClassVar[int]
    UNCLAIMED_FIELD_NUMBER: _ClassVar[int]
    GUARD_FIELD_NUMBER: _ClassVar[int]
    GUARD_TEXT_FIELD_NUMBER: _ClassVar[int]
    NEIGHBOUR_TRAPS_FIELD_NUMBER: _ClassVar[int]
    NEIGHBOURS_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    dma_id: int
    name: str
    peripheral_text: str
    direction: str
    mode: str
    running: bool
    buffer_name: str
    buffer_address: int
    buffer_bytes: int
    length: int
    width: int
    position: int
    announced: int
    laps: int
    elements: int
    overruns: int
    unclaimed: int
    guard: DmaGuard
    guard_text: str
    neighbour_traps: int
    neighbours: _containers.RepeatedScalarFieldContainer[str]
    state_text: str
    def __init__(self, dma_id: _Optional[int] = ..., name: _Optional[str] = ..., peripheral_text: _Optional[str] = ..., direction: _Optional[str] = ..., mode: _Optional[str] = ..., running: _Optional[bool] = ..., buffer_name: _Optional[str] = ..., buffer_address: _Optional[int] = ..., buffer_bytes: _Optional[int] = ..., length: _Optional[int] = ..., width: _Optional[int] = ..., position: _Optional[int] = ..., announced: _Optional[int] = ..., laps: _Optional[int] = ..., elements: _Optional[int] = ..., overruns: _Optional[int] = ..., unclaimed: _Optional[int] = ..., guard: _Optional[_Union[DmaGuard, str]] = ..., guard_text: _Optional[str] = ..., neighbour_traps: _Optional[int] = ..., neighbours: _Optional[_Iterable[str]] = ..., state_text: _Optional[str] = ...) -> None: ...

class DmaReport(_message.Message):
    __slots__ = ("channels", "note", "installed")
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    channels: _containers.RepeatedCompositeFieldContainer[DmaChannelView]
    note: str
    installed: bool
    def __init__(self, channels: _Optional[_Iterable[_Union[DmaChannelView, _Mapping]]] = ..., note: _Optional[str] = ..., installed: _Optional[bool] = ...) -> None: ...

class RunFindingFilter(_message.Message):
    __slots__ = ("kinds", "known_revision")
    KINDS_FIELD_NUMBER: _ClassVar[int]
    KNOWN_REVISION_FIELD_NUMBER: _ClassVar[int]
    kinds: _containers.RepeatedScalarFieldContainer[str]
    known_revision: int
    def __init__(self, kinds: _Optional[_Iterable[str]] = ..., known_revision: _Optional[int] = ...) -> None: ...

class RunFinding(_message.Message):
    __slots__ = ("key", "kind", "severity", "title", "explanation", "sim_us", "event_seq", "occurrences", "source_id", "dma_id", "places", "check_text")
    KEY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EXPLANATION_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    OCCURRENCES_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    DMA_ID_FIELD_NUMBER: _ClassVar[int]
    PLACES_FIELD_NUMBER: _ClassVar[int]
    CHECK_TEXT_FIELD_NUMBER: _ClassVar[int]
    key: str
    kind: str
    severity: Tier
    title: str
    explanation: str
    sim_us: int
    event_seq: int
    occurrences: int
    source_id: int
    dma_id: int
    places: _containers.RepeatedCompositeFieldContainer[CodePlace]
    check_text: str
    def __init__(self, key: _Optional[str] = ..., kind: _Optional[str] = ..., severity: _Optional[_Union[Tier, str]] = ..., title: _Optional[str] = ..., explanation: _Optional[str] = ..., sim_us: _Optional[int] = ..., event_seq: _Optional[int] = ..., occurrences: _Optional[int] = ..., source_id: _Optional[int] = ..., dma_id: _Optional[int] = ..., places: _Optional[_Iterable[_Union[CodePlace, _Mapping]]] = ..., check_text: _Optional[str] = ...) -> None: ...

class RunFindingList(_message.Message):
    __slots__ = ("revision", "unchanged", "findings", "note")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    UNCHANGED_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    revision: int
    unchanged: bool
    findings: _containers.RepeatedCompositeFieldContainer[RunFinding]
    note: str
    def __init__(self, revision: _Optional[int] = ..., unchanged: _Optional[bool] = ..., findings: _Optional[_Iterable[_Union[RunFinding, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class RaceRequest(_message.Message):
    __slots__ = ("on", "source_id", "strategy")
    ON_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    STRATEGY_FIELD_NUMBER: _ClassVar[int]
    on: bool
    source_id: int
    strategy: RaceStrategy
    def __init__(self, on: _Optional[bool] = ..., source_id: _Optional[int] = ..., strategy: _Optional[_Union[RaceStrategy, str]] = ...) -> None: ...

class RaceView(_message.Message):
    __slots__ = ("on", "source_id", "source_name", "points_seen", "points_covered", "cycles", "coverage_text", "uncovered", "ack")
    ON_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    POINTS_SEEN_FIELD_NUMBER: _ClassVar[int]
    POINTS_COVERED_FIELD_NUMBER: _ClassVar[int]
    CYCLES_FIELD_NUMBER: _ClassVar[int]
    COVERAGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNCOVERED_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    on: bool
    source_id: int
    source_name: str
    points_seen: int
    points_covered: int
    cycles: int
    coverage_text: str
    uncovered: _containers.RepeatedCompositeFieldContainer[CodePlace]
    ack: Ack
    def __init__(self, on: _Optional[bool] = ..., source_id: _Optional[int] = ..., source_name: _Optional[str] = ..., points_seen: _Optional[int] = ..., points_covered: _Optional[int] = ..., cycles: _Optional[int] = ..., coverage_text: _Optional[str] = ..., uncovered: _Optional[_Iterable[_Union[CodePlace, _Mapping]]] = ..., ack: _Optional[_Union[Ack, _Mapping]] = ...) -> None: ...

class EventLinkRequest(_message.Message):
    __slots__ = ("from_node", "from_port", "to_node", "to_port", "is_state")
    FROM_NODE_FIELD_NUMBER: _ClassVar[int]
    FROM_PORT_FIELD_NUMBER: _ClassVar[int]
    TO_NODE_FIELD_NUMBER: _ClassVar[int]
    TO_PORT_FIELD_NUMBER: _ClassVar[int]
    IS_STATE_FIELD_NUMBER: _ClassVar[int]
    from_node: str
    from_port: int
    to_node: str
    to_port: int
    is_state: bool
    def __init__(self, from_node: _Optional[str] = ..., from_port: _Optional[int] = ..., to_node: _Optional[str] = ..., to_port: _Optional[int] = ..., is_state: _Optional[bool] = ...) -> None: ...

class ChainGroupRequest(_message.Message):
    __slots__ = ("group_key", "name", "enabled", "part", "part_starter")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    PART_STARTER_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    name: str
    enabled: bool
    part: bool
    part_starter: str
    def __init__(self, group_key: _Optional[str] = ..., name: _Optional[str] = ..., enabled: _Optional[bool] = ..., part: _Optional[bool] = ..., part_starter: _Optional[str] = ...) -> None: ...

class ChainBlockRequest(_message.Message):
    __slots__ = ("condition", "threshold", "logic", "action", "min_gap_us")
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    LOGIC_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    MIN_GAP_US_FIELD_NUMBER: _ClassVar[int]
    condition: TriggerCondition
    threshold: ThresholdSettings
    logic: ChainLogic
    action: ChainAction
    min_gap_us: int
    def __init__(self, condition: _Optional[_Union[TriggerCondition, _Mapping]] = ..., threshold: _Optional[_Union[ThresholdSettings, _Mapping]] = ..., logic: _Optional[_Union[ChainLogic, _Mapping]] = ..., action: _Optional[_Union[ChainAction, _Mapping]] = ..., min_gap_us: _Optional[int] = ...) -> None: ...

class BusReceivedCondition(_message.Message):
    __slots__ = ("bus_id", "address", "address_mask", "extended", "direction", "pattern", "pattern_mask")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_MASK_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    PATTERN_MASK_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    address: int
    address_mask: int
    extended: bool
    direction: Direction
    pattern: bytes
    pattern_mask: bytes
    def __init__(self, bus_id: _Optional[int] = ..., address: _Optional[int] = ..., address_mask: _Optional[int] = ..., extended: _Optional[bool] = ..., direction: _Optional[_Union[Direction, str]] = ..., pattern: _Optional[bytes] = ..., pattern_mask: _Optional[bytes] = ...) -> None: ...

class BusTimeoutCondition(_message.Message):
    __slots__ = ("bus_id", "address", "address_mask", "extended", "direction", "duration_us", "after_first_message")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_MASK_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIRST_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    address: int
    address_mask: int
    extended: bool
    direction: Direction
    duration_us: int
    after_first_message: bool
    def __init__(self, bus_id: _Optional[int] = ..., address: _Optional[int] = ..., address_mask: _Optional[int] = ..., extended: _Optional[bool] = ..., direction: _Optional[_Union[Direction, str]] = ..., duration_us: _Optional[int] = ..., after_first_message: _Optional[bool] = ...) -> None: ...

class ClockCondition(_message.Message):
    __slots__ = ("period_us", "phase_us")
    PERIOD_US_FIELD_NUMBER: _ClassVar[int]
    PHASE_US_FIELD_NUMBER: _ClassVar[int]
    period_us: int
    phase_us: int
    def __init__(self, period_us: _Optional[int] = ..., phase_us: _Optional[int] = ...) -> None: ...

class StartCondition(_message.Message):
    __slots__ = ("first_life_only",)
    FIRST_LIFE_ONLY_FIELD_NUMBER: _ClassVar[int]
    first_life_only: bool
    def __init__(self, first_life_only: _Optional[bool] = ...) -> None: ...

class InterruptCondition(_message.Message):
    __slots__ = ("source_id", "on_entry")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    ON_ENTRY_FIELD_NUMBER: _ClassVar[int]
    source_id: int
    on_entry: bool
    def __init__(self, source_id: _Optional[int] = ..., on_entry: _Optional[bool] = ...) -> None: ...

class ResetCondition(_message.Message):
    __slots__ = ("cause",)
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    cause: ResetCause
    def __init__(self, cause: _Optional[_Union[ResetCause, str]] = ...) -> None: ...

class ThresholdSettings(_message.Message):
    __slots__ = ("level", "hysteresis", "direction", "check_us")
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    HYSTERESIS_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    CHECK_US_FIELD_NUMBER: _ClassVar[int]
    level: float
    hysteresis: float
    direction: EdgePolarity
    check_us: int
    def __init__(self, level: _Optional[float] = ..., hysteresis: _Optional[float] = ..., direction: _Optional[_Union[EdgePolarity, str]] = ..., check_us: _Optional[int] = ...) -> None: ...

class ChainLogic(_message.Message):
    __slots__ = ("delay", "counter", "once", "all_of", "any_of", "gate", "sequence")
    DELAY_FIELD_NUMBER: _ClassVar[int]
    COUNTER_FIELD_NUMBER: _ClassVar[int]
    ONCE_FIELD_NUMBER: _ClassVar[int]
    ALL_OF_FIELD_NUMBER: _ClassVar[int]
    ANY_OF_FIELD_NUMBER: _ClassVar[int]
    GATE_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    delay: DelayLogic
    counter: CounterLogic
    once: Empty
    all_of: Empty
    any_of: Empty
    gate: Empty
    sequence: SequenceLogic
    def __init__(self, delay: _Optional[_Union[DelayLogic, _Mapping]] = ..., counter: _Optional[_Union[CounterLogic, _Mapping]] = ..., once: _Optional[_Union[Empty, _Mapping]] = ..., all_of: _Optional[_Union[Empty, _Mapping]] = ..., any_of: _Optional[_Union[Empty, _Mapping]] = ..., gate: _Optional[_Union[Empty, _Mapping]] = ..., sequence: _Optional[_Union[SequenceLogic, _Mapping]] = ...) -> None: ...

class DelayLogic(_message.Message):
    __slots__ = ("delay_us", "while_waiting")
    class WhileWaiting(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        QUEUED: _ClassVar[DelayLogic.WhileWaiting]
        RESTART: _ClassVar[DelayLogic.WhileWaiting]
        DROPPED: _ClassVar[DelayLogic.WhileWaiting]
    QUEUED: DelayLogic.WhileWaiting
    RESTART: DelayLogic.WhileWaiting
    DROPPED: DelayLogic.WhileWaiting
    DELAY_US_FIELD_NUMBER: _ClassVar[int]
    WHILE_WAITING_FIELD_NUMBER: _ClassVar[int]
    delay_us: int
    while_waiting: DelayLogic.WhileWaiting
    def __init__(self, delay_us: _Optional[int] = ..., while_waiting: _Optional[_Union[DelayLogic.WhileWaiting, str]] = ...) -> None: ...

class CounterLogic(_message.Message):
    __slots__ = ("n", "only_nth")
    N_FIELD_NUMBER: _ClassVar[int]
    ONLY_NTH_FIELD_NUMBER: _ClassVar[int]
    n: int
    only_nth: bool
    def __init__(self, n: _Optional[int] = ..., only_nth: _Optional[bool] = ...) -> None: ...

class SequenceLogic(_message.Message):
    __slots__ = ("steps", "restart_on_start")
    STEPS_FIELD_NUMBER: _ClassVar[int]
    RESTART_ON_START_FIELD_NUMBER: _ClassVar[int]
    steps: _containers.RepeatedCompositeFieldContainer[SequenceStepRequest]
    restart_on_start: bool
    def __init__(self, steps: _Optional[_Iterable[_Union[SequenceStepRequest, _Mapping]]] = ..., restart_on_start: _Optional[bool] = ...) -> None: ...

class SequenceStepRequest(_message.Message):
    __slots__ = ("kind", "label", "duration_us")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        DO: _ClassVar[SequenceStepRequest.Kind]
        WAIT: _ClassVar[SequenceStepRequest.Kind]
        WAIT_FOR: _ClassVar[SequenceStepRequest.Kind]
        EXPECT_NONE: _ClassVar[SequenceStepRequest.Kind]
    DO: SequenceStepRequest.Kind
    WAIT: SequenceStepRequest.Kind
    WAIT_FOR: SequenceStepRequest.Kind
    EXPECT_NONE: SequenceStepRequest.Kind
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DURATION_US_FIELD_NUMBER: _ClassVar[int]
    kind: SequenceStepRequest.Kind
    label: str
    duration_us: int
    def __init__(self, kind: _Optional[_Union[SequenceStepRequest.Kind, str]] = ..., label: _Optional[str] = ..., duration_us: _Optional[int] = ...) -> None: ...

class ChainAction(_message.Message):
    __slots__ = ("send", "reply", "pin", "mark", "hold", "signal", "fault", "interrupt", "reset", "group", "sample")
    SEND_FIELD_NUMBER: _ClassVar[int]
    REPLY_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    MARK_FIELD_NUMBER: _ClassVar[int]
    HOLD_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    INTERRUPT_FIELD_NUMBER: _ClassVar[int]
    RESET_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_FIELD_NUMBER: _ClassVar[int]
    send: BusMessageAction
    reply: BusMessageAction
    pin: PinAction
    mark: MarkAction
    hold: HoldAction
    signal: SignalSwitchAction
    fault: FaultAction
    interrupt: InterruptRaiseAction
    reset: ResetAction
    group: GroupSwitchAction
    sample: SampleAction
    def __init__(self, send: _Optional[_Union[BusMessageAction, _Mapping]] = ..., reply: _Optional[_Union[BusMessageAction, _Mapping]] = ..., pin: _Optional[_Union[PinAction, _Mapping]] = ..., mark: _Optional[_Union[MarkAction, _Mapping]] = ..., hold: _Optional[_Union[HoldAction, _Mapping]] = ..., signal: _Optional[_Union[SignalSwitchAction, _Mapping]] = ..., fault: _Optional[_Union[FaultAction, _Mapping]] = ..., interrupt: _Optional[_Union[InterruptRaiseAction, _Mapping]] = ..., reset: _Optional[_Union[ResetAction, _Mapping]] = ..., group: _Optional[_Union[GroupSwitchAction, _Mapping]] = ..., sample: _Optional[_Union[SampleAction, _Mapping]] = ...) -> None: ...

class BusMessageAction(_message.Message):
    __slots__ = ("message", "fields", "answer_after_us", "text", "length")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    ANSWER_AFTER_US_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    message: BusMessage
    fields: _containers.RepeatedCompositeFieldContainer[MessageField]
    answer_after_us: int
    text: str
    length: int
    def __init__(self, message: _Optional[_Union[BusMessage, _Mapping]] = ..., fields: _Optional[_Iterable[_Union[MessageField, _Mapping]]] = ..., answer_after_us: _Optional[int] = ..., text: _Optional[str] = ..., length: _Optional[int] = ...) -> None: ...

class MessageField(_message.Message):
    __slots__ = ("name", "constant", "signal_input", "request_bit", "count", "start_bit", "length", "big_endian", "is_signed", "scale", "offset", "dbc_message")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONSTANT_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_INPUT_FIELD_NUMBER: _ClassVar[int]
    REQUEST_BIT_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    START_BIT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    BIG_ENDIAN_FIELD_NUMBER: _ClassVar[int]
    IS_SIGNED_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    DBC_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    name: str
    constant: int
    signal_input: int
    request_bit: int
    count: Empty
    start_bit: int
    length: int
    big_endian: bool
    is_signed: bool
    scale: float
    offset: float
    dbc_message: str
    def __init__(self, name: _Optional[str] = ..., constant: _Optional[int] = ..., signal_input: _Optional[int] = ..., request_bit: _Optional[int] = ..., count: _Optional[_Union[Empty, _Mapping]] = ..., start_bit: _Optional[int] = ..., length: _Optional[int] = ..., big_endian: _Optional[bool] = ..., is_signed: _Optional[bool] = ..., scale: _Optional[float] = ..., offset: _Optional[float] = ..., dbc_message: _Optional[str] = ...) -> None: ...

class PinAction(_message.Message):
    __slots__ = ("pin_id", "action", "press_level", "press_us")
    class Do(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        HIGH: _ClassVar[PinAction.Do]
        LOW: _ClassVar[PinAction.Do]
        PRESS: _ClassVar[PinAction.Do]
    HIGH: PinAction.Do
    LOW: PinAction.Do
    PRESS: PinAction.Do
    class PressLevel(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ACTIVE: _ClassVar[PinAction.PressLevel]
        PRESS_HIGH: _ClassVar[PinAction.PressLevel]
        PRESS_LOW: _ClassVar[PinAction.PressLevel]
    ACTIVE: PinAction.PressLevel
    PRESS_HIGH: PinAction.PressLevel
    PRESS_LOW: PinAction.PressLevel
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    PRESS_LEVEL_FIELD_NUMBER: _ClassVar[int]
    PRESS_US_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    action: PinAction.Do
    press_level: PinAction.PressLevel
    press_us: int
    def __init__(self, pin_id: _Optional[int] = ..., action: _Optional[_Union[PinAction.Do, str]] = ..., press_level: _Optional[_Union[PinAction.PressLevel, str]] = ..., press_us: _Optional[int] = ...) -> None: ...

class MarkAction(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class HoldAction(_message.Message):
    __slots__ = ("after_us",)
    AFTER_US_FIELD_NUMBER: _ClassVar[int]
    after_us: int
    def __init__(self, after_us: _Optional[int] = ...) -> None: ...

class SignalSwitchAction(_message.Message):
    __slots__ = ("node", "channel_id", "action", "to", "over_us")
    class Do(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        START: _ClassVar[SignalSwitchAction.Do]
        STOP: _ClassVar[SignalSwitchAction.Do]
        STEP: _ClassVar[SignalSwitchAction.Do]
        RAMP: _ClassVar[SignalSwitchAction.Do]
        SET: _ClassVar[SignalSwitchAction.Do]
        HOLD_AT: _ClassVar[SignalSwitchAction.Do]
    START: SignalSwitchAction.Do
    STOP: SignalSwitchAction.Do
    STEP: SignalSwitchAction.Do
    RAMP: SignalSwitchAction.Do
    SET: SignalSwitchAction.Do
    HOLD_AT: SignalSwitchAction.Do
    NODE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    OVER_US_FIELD_NUMBER: _ClassVar[int]
    node: str
    channel_id: int
    action: SignalSwitchAction.Do
    to: float
    over_us: int
    def __init__(self, node: _Optional[str] = ..., channel_id: _Optional[int] = ..., action: _Optional[_Union[SignalSwitchAction.Do, str]] = ..., to: _Optional[float] = ..., over_us: _Optional[int] = ...) -> None: ...

class FaultAction(_message.Message):
    __slots__ = ("kind", "channel_id", "for_us", "amplitude", "bus_id", "address", "address_mask", "next", "byte_index", "bit")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STICK: _ClassVar[FaultAction.Kind]
        NOISE_ON: _ClassVar[FaultAction.Kind]
        NOISE_OFF: _ClassVar[FaultAction.Kind]
        DROP: _ClassVar[FaultAction.Kind]
        ERROR_FRAME: _ClassVar[FaultAction.Kind]
        FLIP: _ClassVar[FaultAction.Kind]
        POWER_CUT: _ClassVar[FaultAction.Kind]
    STICK: FaultAction.Kind
    NOISE_ON: FaultAction.Kind
    NOISE_OFF: FaultAction.Kind
    DROP: FaultAction.Kind
    ERROR_FRAME: FaultAction.Kind
    FLIP: FaultAction.Kind
    POWER_CUT: FaultAction.Kind
    KIND_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FOR_US_FIELD_NUMBER: _ClassVar[int]
    AMPLITUDE_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_MASK_FIELD_NUMBER: _ClassVar[int]
    NEXT_FIELD_NUMBER: _ClassVar[int]
    BYTE_INDEX_FIELD_NUMBER: _ClassVar[int]
    BIT_FIELD_NUMBER: _ClassVar[int]
    kind: FaultAction.Kind
    channel_id: int
    for_us: int
    amplitude: float
    bus_id: int
    address: int
    address_mask: int
    next: int
    byte_index: int
    bit: int
    def __init__(self, kind: _Optional[_Union[FaultAction.Kind, str]] = ..., channel_id: _Optional[int] = ..., for_us: _Optional[int] = ..., amplitude: _Optional[float] = ..., bus_id: _Optional[int] = ..., address: _Optional[int] = ..., address_mask: _Optional[int] = ..., next: _Optional[int] = ..., byte_index: _Optional[int] = ..., bit: _Optional[int] = ...) -> None: ...

class InterruptRaiseAction(_message.Message):
    __slots__ = ("source_id",)
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    source_id: int
    def __init__(self, source_id: _Optional[int] = ...) -> None: ...

class GroupSwitchAction(_message.Message):
    __slots__ = ("group_key", "action")
    class Do(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OFF: _ClassVar[GroupSwitchAction.Do]
        ON: _ClassVar[GroupSwitchAction.Do]
        TOGGLE: _ClassVar[GroupSwitchAction.Do]
    OFF: GroupSwitchAction.Do
    ON: GroupSwitchAction.Do
    TOGGLE: GroupSwitchAction.Do
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    action: GroupSwitchAction.Do
    def __init__(self, group_key: _Optional[str] = ..., action: _Optional[_Union[GroupSwitchAction.Do, str]] = ...) -> None: ...

class ResetAction(_message.Message):
    __slots__ = ("cause",)
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    cause: ResetCause
    def __init__(self, cause: _Optional[_Union[ResetCause, str]] = ...) -> None: ...

class ChainFire(_message.Message):
    __slots__ = ("chain_id", "block", "kind", "fire_n", "hold_at_us", "step", "text", "cause_block")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FIRED: _ClassVar[ChainFire.Kind]
        ACTED: _ClassVar[ChainFire.Kind]
        STEP: _ClassVar[ChainFire.Kind]
        DONE: _ClassVar[ChainFire.Kind]
        FAILED: _ClassVar[ChainFire.Kind]
        DROPPED: _ClassVar[ChainFire.Kind]
        LOOPED: _ClassVar[ChainFire.Kind]
    FIRED: ChainFire.Kind
    ACTED: ChainFire.Kind
    STEP: ChainFire.Kind
    DONE: ChainFire.Kind
    FAILED: ChainFire.Kind
    DROPPED: ChainFire.Kind
    LOOPED: ChainFire.Kind
    CHAIN_ID_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIRE_N_FIELD_NUMBER: _ClassVar[int]
    HOLD_AT_US_FIELD_NUMBER: _ClassVar[int]
    STEP_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CAUSE_BLOCK_FIELD_NUMBER: _ClassVar[int]
    chain_id: int
    block: int
    kind: ChainFire.Kind
    fire_n: int
    hold_at_us: int
    step: int
    text: str
    cause_block: int
    def __init__(self, chain_id: _Optional[int] = ..., block: _Optional[int] = ..., kind: _Optional[_Union[ChainFire.Kind, str]] = ..., fire_n: _Optional[int] = ..., hold_at_us: _Optional[int] = ..., step: _Optional[int] = ..., text: _Optional[str] = ..., cause_block: _Optional[int] = ...) -> None: ...

class GraphCheckView(_message.Message):
    __slots__ = ("problems", "capacity")
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_FIELD_NUMBER: _ClassVar[int]
    problems: _containers.RepeatedCompositeFieldContainer[GraphProblem]
    capacity: ChainCapacityView
    def __init__(self, problems: _Optional[_Iterable[_Union[GraphProblem, _Mapping]]] = ..., capacity: _Optional[_Union[ChainCapacityView, _Mapping]] = ...) -> None: ...

class GraphProblem(_message.Message):
    __slots__ = ("kind", "node_key", "group_key", "link", "text", "pin_id", "severity", "label")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OPEN: _ClassVar[GraphProblem.Kind]
        WRONG_PORT: _ClassVar[GraphProblem.Kind]
        CYCLE: _ClassVar[GraphProblem.Kind]
        UNKNOWN_TARGET: _ClassVar[GraphProblem.Kind]
        INVALID: _ClassVar[GraphProblem.Kind]
        CAPACITY: _ClassVar[GraphProblem.Kind]
        NEEDS_PRO: _ClassVar[GraphProblem.Kind]
        OVERRIDDEN: _ClassVar[GraphProblem.Kind]
        CONFLICT: _ClassVar[GraphProblem.Kind]
        CROSSING: _ClassVar[GraphProblem.Kind]
    OPEN: GraphProblem.Kind
    WRONG_PORT: GraphProblem.Kind
    CYCLE: GraphProblem.Kind
    UNKNOWN_TARGET: GraphProblem.Kind
    INVALID: GraphProblem.Kind
    CAPACITY: GraphProblem.Kind
    NEEDS_PRO: GraphProblem.Kind
    OVERRIDDEN: GraphProblem.Kind
    CONFLICT: GraphProblem.Kind
    CROSSING: GraphProblem.Kind
    class Severity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ERROR: _ClassVar[GraphProblem.Severity]
        WARNING: _ClassVar[GraphProblem.Severity]
        NOTE: _ClassVar[GraphProblem.Severity]
    ERROR: GraphProblem.Severity
    WARNING: GraphProblem.Severity
    NOTE: GraphProblem.Severity
    KIND_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    kind: GraphProblem.Kind
    node_key: str
    group_key: str
    link: str
    text: str
    pin_id: int
    severity: GraphProblem.Severity
    label: str
    def __init__(self, kind: _Optional[_Union[GraphProblem.Kind, str]] = ..., node_key: _Optional[str] = ..., group_key: _Optional[str] = ..., link: _Optional[str] = ..., text: _Optional[str] = ..., pin_id: _Optional[int] = ..., severity: _Optional[_Union[GraphProblem.Severity, str]] = ..., label: _Optional[str] = ...) -> None: ...

class ChainCapacityView(_message.Message):
    __slots__ = ("conditions_used", "conditions_max", "actions_used", "actions_max", "logic_used", "logic_max", "text")
    CONDITIONS_USED_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_MAX_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_USED_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_MAX_FIELD_NUMBER: _ClassVar[int]
    LOGIC_USED_FIELD_NUMBER: _ClassVar[int]
    LOGIC_MAX_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    conditions_used: int
    conditions_max: int
    actions_used: int
    actions_max: int
    logic_used: int
    logic_max: int
    text: str
    def __init__(self, conditions_used: _Optional[int] = ..., conditions_max: _Optional[int] = ..., actions_used: _Optional[int] = ..., actions_max: _Optional[int] = ..., logic_used: _Optional[int] = ..., logic_max: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class ChainList(_message.Message):
    __slots__ = ("nodes", "groups", "sequences", "capacity", "position")
    NODES_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    SEQUENCES_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[ChainNodeView]
    groups: _containers.RepeatedCompositeFieldContainer[ChainGroupView]
    sequences: _containers.RepeatedCompositeFieldContainer[SequenceStateView]
    capacity: ChainCapacityView
    position: ViewPosition
    def __init__(self, nodes: _Optional[_Iterable[_Union[ChainNodeView, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[ChainGroupView, _Mapping]]] = ..., sequences: _Optional[_Iterable[_Union[SequenceStateView, _Mapping]]] = ..., capacity: _Optional[_Union[ChainCapacityView, _Mapping]] = ..., position: _Optional[_Union[ViewPosition, _Mapping]] = ...) -> None: ...

class ChainNodeView(_message.Message):
    __slots__ = ("node_key", "group_key", "chain_id", "block", "installed", "state", "state_text", "summary_text", "refusal_text", "fire_count", "last_fire_us", "detail_text", "interval_text", "is_locked", "kind", "settings", "writes_also")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OFF: _ClassVar[ChainNodeView.State]
        ARMED: _ClassVar[ChainNodeView.State]
        FIRED: _ClassVar[ChainNodeView.State]
        DONE: _ClassVar[ChainNodeView.State]
        RUNNING: _ClassVar[ChainNodeView.State]
        FAILED: _ClassVar[ChainNodeView.State]
        HOLDING: _ClassVar[ChainNodeView.State]
        INCOMPLETE: _ClassVar[ChainNodeView.State]
        REFUSED: _ClassVar[ChainNodeView.State]
        NEEDS_PRO: _ClassVar[ChainNodeView.State]
    OFF: ChainNodeView.State
    ARMED: ChainNodeView.State
    FIRED: ChainNodeView.State
    DONE: ChainNodeView.State
    RUNNING: ChainNodeView.State
    FAILED: ChainNodeView.State
    HOLDING: ChainNodeView.State
    INCOMPLETE: ChainNodeView.State
    REFUSED: ChainNodeView.State
    NEEDS_PRO: ChainNodeView.State
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    CHAIN_ID_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    FIRE_COUNT_FIELD_NUMBER: _ClassVar[int]
    LAST_FIRE_US_FIELD_NUMBER: _ClassVar[int]
    DETAIL_TEXT_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_LOCKED_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    WRITES_ALSO_FIELD_NUMBER: _ClassVar[int]
    node_key: str
    group_key: str
    chain_id: int
    block: int
    installed: bool
    state: ChainNodeView.State
    state_text: str
    summary_text: str
    refusal_text: str
    fire_count: int
    last_fire_us: int
    detail_text: str
    interval_text: str
    is_locked: bool
    kind: str
    settings: ChainBlockRequest
    writes_also: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, node_key: _Optional[str] = ..., group_key: _Optional[str] = ..., chain_id: _Optional[int] = ..., block: _Optional[int] = ..., installed: _Optional[bool] = ..., state: _Optional[_Union[ChainNodeView.State, str]] = ..., state_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., refusal_text: _Optional[str] = ..., fire_count: _Optional[int] = ..., last_fire_us: _Optional[int] = ..., detail_text: _Optional[str] = ..., interval_text: _Optional[str] = ..., is_locked: _Optional[bool] = ..., kind: _Optional[str] = ..., settings: _Optional[_Union[ChainBlockRequest, _Mapping]] = ..., writes_also: _Optional[_Iterable[str]] = ...) -> None: ...

class ChainGroupView(_message.Message):
    __slots__ = ("group_key", "name", "enabled", "state_text", "event_blocks", "signal_blocks", "needs_pro", "problem_text", "trigger_id", "links", "switched_by_text", "switched_at_us", "off_text", "part", "part_text")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    EVENT_BLOCKS_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_BLOCKS_FIELD_NUMBER: _ClassVar[int]
    NEEDS_PRO_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_ID_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    SWITCHED_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    SWITCHED_AT_US_FIELD_NUMBER: _ClassVar[int]
    OFF_TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    PART_TEXT_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    name: str
    enabled: bool
    state_text: str
    event_blocks: int
    signal_blocks: int
    needs_pro: bool
    problem_text: str
    trigger_id: int
    links: _containers.RepeatedCompositeFieldContainer[EventLinkRequest]
    switched_by_text: str
    switched_at_us: int
    off_text: str
    part: bool
    part_text: str
    def __init__(self, group_key: _Optional[str] = ..., name: _Optional[str] = ..., enabled: _Optional[bool] = ..., state_text: _Optional[str] = ..., event_blocks: _Optional[int] = ..., signal_blocks: _Optional[int] = ..., needs_pro: _Optional[bool] = ..., problem_text: _Optional[str] = ..., trigger_id: _Optional[int] = ..., links: _Optional[_Iterable[_Union[EventLinkRequest, _Mapping]]] = ..., switched_by_text: _Optional[str] = ..., switched_at_us: _Optional[int] = ..., off_text: _Optional[str] = ..., part: _Optional[bool] = ..., part_text: _Optional[str] = ...) -> None: ...

class SequenceStateView(_message.Message):
    __slots__ = ("node_key", "step_index", "step_count", "state", "step_text", "failure_text", "step_times_us")
    class State(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        WAITING: _ClassVar[SequenceStateView.State]
        RUNNING: _ClassVar[SequenceStateView.State]
        DONE: _ClassVar[SequenceStateView.State]
        FAILED: _ClassVar[SequenceStateView.State]
    WAITING: SequenceStateView.State
    RUNNING: SequenceStateView.State
    DONE: SequenceStateView.State
    FAILED: SequenceStateView.State
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    STEP_INDEX_FIELD_NUMBER: _ClassVar[int]
    STEP_COUNT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STEP_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAILURE_TEXT_FIELD_NUMBER: _ClassVar[int]
    STEP_TIMES_US_FIELD_NUMBER: _ClassVar[int]
    node_key: str
    step_index: int
    step_count: int
    state: SequenceStateView.State
    step_text: str
    failure_text: str
    step_times_us: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, node_key: _Optional[str] = ..., step_index: _Optional[int] = ..., step_count: _Optional[int] = ..., state: _Optional[_Union[SequenceStateView.State, str]] = ..., step_text: _Optional[str] = ..., failure_text: _Optional[str] = ..., step_times_us: _Optional[_Iterable[int]] = ...) -> None: ...

class GraphPartSwitch(_message.Message):
    __slots__ = ("group_key", "node_key", "enabled")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    node_key: str
    enabled: bool
    def __init__(self, group_key: _Optional[str] = ..., node_key: _Optional[str] = ..., enabled: _Optional[bool] = ...) -> None: ...

class GraphPartsSwitch(_message.Message):
    __slots__ = ("parts", "when")
    PARTS_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    parts: _containers.RepeatedCompositeFieldContainer[GraphPartSwitch]
    when: When
    def __init__(self, parts: _Optional[_Iterable[_Union[GraphPartSwitch, _Mapping]]] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class GraphSwitchEvent(_message.Message):
    __slots__ = ("group_key", "node_key", "enabled", "by_text")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    node_key: str
    enabled: bool
    by_text: str
    def __init__(self, group_key: _Optional[str] = ..., node_key: _Optional[str] = ..., enabled: _Optional[bool] = ..., by_text: _Optional[str] = ...) -> None: ...

class ChainGroupSwitch(_message.Message):
    __slots__ = ("group_key", "enabled", "when")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    enabled: bool
    when: When
    def __init__(self, group_key: _Optional[str] = ..., enabled: _Optional[bool] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class ChainBlockCatalogue(_message.Message):
    __slots__ = ("kinds",)
    KINDS_FIELD_NUMBER: _ClassVar[int]
    kinds: _containers.RepeatedCompositeFieldContainer[ChainBlockKind]
    def __init__(self, kinds: _Optional[_Iterable[_Union[ChainBlockKind, _Mapping]]] = ...) -> None: ...

class ChainBlockKind(_message.Message):
    __slots__ = ("kind", "category", "display_name", "description", "inputs", "outputs", "is_pro", "is_locked", "locked_text", "step")
    KIND_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    IS_PRO_FIELD_NUMBER: _ClassVar[int]
    IS_LOCKED_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TEXT_FIELD_NUMBER: _ClassVar[int]
    STEP_FIELD_NUMBER: _ClassVar[int]
    kind: str
    category: str
    display_name: str
    description: str
    inputs: _containers.RepeatedCompositeFieldContainer[ChainPortView]
    outputs: _containers.RepeatedCompositeFieldContainer[ChainPortView]
    is_pro: bool
    is_locked: bool
    locked_text: str
    step: int
    def __init__(self, kind: _Optional[str] = ..., category: _Optional[str] = ..., display_name: _Optional[str] = ..., description: _Optional[str] = ..., inputs: _Optional[_Iterable[_Union[ChainPortView, _Mapping]]] = ..., outputs: _Optional[_Iterable[_Union[ChainPortView, _Mapping]]] = ..., is_pro: _Optional[bool] = ..., is_locked: _Optional[bool] = ..., locked_text: _Optional[str] = ..., step: _Optional[int] = ...) -> None: ...

class ChainPortView(_message.Message):
    __slots__ = ("name", "kind", "grows")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        EVENT: _ClassVar[ChainPortView.Kind]
        STATE: _ClassVar[ChainPortView.Kind]
        SIGNAL: _ClassVar[ChainPortView.Kind]
    EVENT: ChainPortView.Kind
    STATE: ChainPortView.Kind
    SIGNAL: ChainPortView.Kind
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    GROWS_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: ChainPortView.Kind
    grows: bool
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[_Union[ChainPortView.Kind, str]] = ..., grows: _Optional[bool] = ...) -> None: ...

class PytestExportRequest(_message.Message):
    __slots__ = ("group_key", "run_for_us")
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    RUN_FOR_US_FIELD_NUMBER: _ClassVar[int]
    group_key: str
    run_for_us: int
    def __init__(self, group_key: _Optional[str] = ..., run_for_us: _Optional[int] = ...) -> None: ...

class PytestExport(_message.Message):
    __slots__ = ("file_name", "text", "warnings")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    WARNINGS_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    text: str
    warnings: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, file_name: _Optional[str] = ..., text: _Optional[str] = ..., warnings: _Optional[_Iterable[str]] = ...) -> None: ...

class DbcRequest(_message.Message):
    __slots__ = ("path",)
    PATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    def __init__(self, path: _Optional[str] = ...) -> None: ...

class DbcView(_message.Message):
    __slots__ = ("path", "problem", "messages")
    PATH_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    path: str
    problem: str
    messages: _containers.RepeatedCompositeFieldContainer[DbcMessageView]
    def __init__(self, path: _Optional[str] = ..., problem: _Optional[str] = ..., messages: _Optional[_Iterable[_Union[DbcMessageView, _Mapping]]] = ...) -> None: ...

class DbcMessageView(_message.Message):
    __slots__ = ("name", "address", "extended", "length", "cycle_us", "signals", "problem")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    CYCLE_US_FIELD_NUMBER: _ClassVar[int]
    SIGNALS_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_FIELD_NUMBER: _ClassVar[int]
    name: str
    address: int
    extended: bool
    length: int
    cycle_us: int
    signals: _containers.RepeatedCompositeFieldContainer[DbcSignalView]
    problem: str
    def __init__(self, name: _Optional[str] = ..., address: _Optional[int] = ..., extended: _Optional[bool] = ..., length: _Optional[int] = ..., cycle_us: _Optional[int] = ..., signals: _Optional[_Iterable[_Union[DbcSignalView, _Mapping]]] = ..., problem: _Optional[str] = ...) -> None: ...

class DbcSignalView(_message.Message):
    __slots__ = ("name", "start_bit", "length", "big_endian", "is_signed", "scale", "offset", "unit", "minimum", "maximum", "is_multiplexer", "multiplexed_by", "value_type")
    NAME_FIELD_NUMBER: _ClassVar[int]
    START_BIT_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    BIG_ENDIAN_FIELD_NUMBER: _ClassVar[int]
    IS_SIGNED_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    MINIMUM_FIELD_NUMBER: _ClassVar[int]
    MAXIMUM_FIELD_NUMBER: _ClassVar[int]
    IS_MULTIPLEXER_FIELD_NUMBER: _ClassVar[int]
    MULTIPLEXED_BY_FIELD_NUMBER: _ClassVar[int]
    VALUE_TYPE_FIELD_NUMBER: _ClassVar[int]
    name: str
    start_bit: int
    length: int
    big_endian: bool
    is_signed: bool
    scale: float
    offset: float
    unit: str
    minimum: float
    maximum: float
    is_multiplexer: bool
    multiplexed_by: _containers.RepeatedCompositeFieldContainer[MultiplexRange]
    value_type: DbcValueType
    def __init__(self, name: _Optional[str] = ..., start_bit: _Optional[int] = ..., length: _Optional[int] = ..., big_endian: _Optional[bool] = ..., is_signed: _Optional[bool] = ..., scale: _Optional[float] = ..., offset: _Optional[float] = ..., unit: _Optional[str] = ..., minimum: _Optional[float] = ..., maximum: _Optional[float] = ..., is_multiplexer: _Optional[bool] = ..., multiplexed_by: _Optional[_Iterable[_Union[MultiplexRange, _Mapping]]] = ..., value_type: _Optional[_Union[DbcValueType, str]] = ...) -> None: ...

class MultiplexRange(_message.Message):
    __slots__ = ("switch_name", "to")
    SWITCH_NAME_FIELD_NUMBER: _ClassVar[int]
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    switch_name: str
    to: int
    def __init__(self, switch_name: _Optional[str] = ..., to: _Optional[int] = ..., **kwargs) -> None: ...

class TableRequest(_message.Message):
    __slots__ = ("path", "value_column", "max_error", "keep_every_point", "unit")
    PATH_FIELD_NUMBER: _ClassVar[int]
    VALUE_COLUMN_FIELD_NUMBER: _ClassVar[int]
    MAX_ERROR_FIELD_NUMBER: _ClassVar[int]
    KEEP_EVERY_POINT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    path: str
    value_column: int
    max_error: float
    keep_every_point: bool
    unit: str
    def __init__(self, path: _Optional[str] = ..., value_column: _Optional[int] = ..., max_error: _Optional[float] = ..., keep_every_point: _Optional[bool] = ..., unit: _Optional[str] = ...) -> None: ...

class TableView(_message.Message):
    __slots__ = ("path", "problem_text", "summary_text", "columns", "value_column", "rows", "times", "values", "preview_times", "preview_values", "simplified_text", "max_error", "hash", "warning_text")
    PATH_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    VALUE_COLUMN_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TIMES_FIELD_NUMBER: _ClassVar[int]
    VALUES_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_TIMES_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_VALUES_FIELD_NUMBER: _ClassVar[int]
    SIMPLIFIED_TEXT_FIELD_NUMBER: _ClassVar[int]
    MAX_ERROR_FIELD_NUMBER: _ClassVar[int]
    HASH_FIELD_NUMBER: _ClassVar[int]
    WARNING_TEXT_FIELD_NUMBER: _ClassVar[int]
    path: str
    problem_text: str
    summary_text: str
    columns: _containers.RepeatedScalarFieldContainer[str]
    value_column: int
    rows: int
    times: _containers.RepeatedScalarFieldContainer[float]
    values: _containers.RepeatedScalarFieldContainer[float]
    preview_times: _containers.RepeatedScalarFieldContainer[float]
    preview_values: _containers.RepeatedScalarFieldContainer[float]
    simplified_text: str
    max_error: float
    hash: str
    warning_text: str
    def __init__(self, path: _Optional[str] = ..., problem_text: _Optional[str] = ..., summary_text: _Optional[str] = ..., columns: _Optional[_Iterable[str]] = ..., value_column: _Optional[int] = ..., rows: _Optional[int] = ..., times: _Optional[_Iterable[float]] = ..., values: _Optional[_Iterable[float]] = ..., preview_times: _Optional[_Iterable[float]] = ..., preview_values: _Optional[_Iterable[float]] = ..., simplified_text: _Optional[str] = ..., max_error: _Optional[float] = ..., hash: _Optional[str] = ..., warning_text: _Optional[str] = ...) -> None: ...

class StarterList(_message.Message):
    __slots__ = ("starters", "unavailable_reason")
    STARTERS_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_REASON_FIELD_NUMBER: _ClassVar[int]
    starters: _containers.RepeatedCompositeFieldContainer[StarterView]
    unavailable_reason: str
    def __init__(self, starters: _Optional[_Iterable[_Union[StarterView, _Mapping]]] = ..., unavailable_reason: _Optional[str] = ...) -> None: ...

class StarterView(_message.Message):
    __slots__ = ("name", "display_name", "description", "search_words", "graph_text", "needs", "needs_text", "is_available", "unavailable_text", "part", "part_title")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SEARCH_WORDS_FIELD_NUMBER: _ClassVar[int]
    GRAPH_TEXT_FIELD_NUMBER: _ClassVar[int]
    NEEDS_FIELD_NUMBER: _ClassVar[int]
    NEEDS_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    PART_TITLE_FIELD_NUMBER: _ClassVar[int]
    name: str
    display_name: str
    description: str
    search_words: _containers.RepeatedScalarFieldContainer[str]
    graph_text: str
    needs: StarterNeeds
    needs_text: str
    is_available: bool
    unavailable_text: str
    part: bool
    part_title: str
    def __init__(self, name: _Optional[str] = ..., display_name: _Optional[str] = ..., description: _Optional[str] = ..., search_words: _Optional[_Iterable[str]] = ..., graph_text: _Optional[str] = ..., needs: _Optional[_Union[StarterNeeds, _Mapping]] = ..., needs_text: _Optional[str] = ..., is_available: _Optional[bool] = ..., unavailable_text: _Optional[str] = ..., part: _Optional[bool] = ..., part_title: _Optional[str] = ...) -> None: ...

class StarterNeeds(_message.Message):
    __slots__ = ("input_pins", "output_pins", "analog_inputs", "models", "pwm_legs")
    INPUT_PINS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_PINS_FIELD_NUMBER: _ClassVar[int]
    ANALOG_INPUTS_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    PWM_LEGS_FIELD_NUMBER: _ClassVar[int]
    input_pins: int
    output_pins: int
    analog_inputs: int
    models: _containers.RepeatedScalarFieldContainer[str]
    pwm_legs: int
    def __init__(self, input_pins: _Optional[int] = ..., output_pins: _Optional[int] = ..., analog_inputs: _Optional[int] = ..., models: _Optional[_Iterable[str]] = ..., pwm_legs: _Optional[int] = ...) -> None: ...

class TaskSwitch(_message.Message):
    __slots__ = ("from_context", "from_name", "to_context", "to_name", "reason")
    FROM_CONTEXT_FIELD_NUMBER: _ClassVar[int]
    FROM_NAME_FIELD_NUMBER: _ClassVar[int]
    TO_CONTEXT_FIELD_NUMBER: _ClassVar[int]
    TO_NAME_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    from_context: int
    from_name: str
    to_context: int
    to_name: str
    reason: SwitchReason
    def __init__(self, from_context: _Optional[int] = ..., from_name: _Optional[str] = ..., to_context: _Optional[int] = ..., to_name: _Optional[str] = ..., reason: _Optional[_Union[SwitchReason, str]] = ...) -> None: ...

class TaskView(_message.Message):
    __slots__ = ("context_id", "name", "state", "state_text", "priority", "priority_text", "stack_words", "stack_text", "entry", "switched_in", "run_text", "host_stack_bytes", "host_deepest_bytes", "host_stack_text")
    CONTEXT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_TEXT_FIELD_NUMBER: _ClassVar[int]
    STACK_WORDS_FIELD_NUMBER: _ClassVar[int]
    STACK_TEXT_FIELD_NUMBER: _ClassVar[int]
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    SWITCHED_IN_FIELD_NUMBER: _ClassVar[int]
    RUN_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_STACK_BYTES_FIELD_NUMBER: _ClassVar[int]
    HOST_DEEPEST_BYTES_FIELD_NUMBER: _ClassVar[int]
    HOST_STACK_TEXT_FIELD_NUMBER: _ClassVar[int]
    context_id: int
    name: str
    state: TaskState
    state_text: str
    priority: int
    priority_text: str
    stack_words: int
    stack_text: str
    entry: CodePlace
    switched_in: int
    run_text: str
    host_stack_bytes: int
    host_deepest_bytes: int
    host_stack_text: str
    def __init__(self, context_id: _Optional[int] = ..., name: _Optional[str] = ..., state: _Optional[_Union[TaskState, str]] = ..., state_text: _Optional[str] = ..., priority: _Optional[int] = ..., priority_text: _Optional[str] = ..., stack_words: _Optional[int] = ..., stack_text: _Optional[str] = ..., entry: _Optional[_Union[CodePlace, _Mapping]] = ..., switched_in: _Optional[int] = ..., run_text: _Optional[str] = ..., host_stack_bytes: _Optional[int] = ..., host_deepest_bytes: _Optional[int] = ..., host_stack_text: _Optional[str] = ...) -> None: ...

class TaskList(_message.Message):
    __slots__ = ("tasks", "state_text")
    TASKS_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    tasks: _containers.RepeatedCompositeFieldContainer[TaskView]
    state_text: str
    def __init__(self, tasks: _Optional[_Iterable[_Union[TaskView, _Mapping]]] = ..., state_text: _Optional[str] = ...) -> None: ...

class LaneSourceRef(_message.Message):
    __slots__ = ("pin_id", "channel_id", "bus_id", "call_function", "event")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_FUNCTION_FIELD_NUMBER: _ClassVar[int]
    EVENT_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    channel_id: int
    bus_id: int
    call_function: str
    event: LaneEvent
    def __init__(self, pin_id: _Optional[int] = ..., channel_id: _Optional[int] = ..., bus_id: _Optional[int] = ..., call_function: _Optional[str] = ..., event: _Optional[_Union[LaneEvent, str]] = ...) -> None: ...

class LaneSummaryRequest(_message.Message):
    __slots__ = ("epoch", "from_us", "to_us", "columns", "lanes")
    EPOCH_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    LANES_FIELD_NUMBER: _ClassVar[int]
    epoch: int
    from_us: int
    to_us: int
    columns: int
    lanes: _containers.RepeatedCompositeFieldContainer[LaneSourceRef]
    def __init__(self, epoch: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., columns: _Optional[int] = ..., lanes: _Optional[_Iterable[_Union[LaneSourceRef, _Mapping]]] = ...) -> None: ...

class ColumnSummary(_message.Message):
    __slots__ = ("events", "first_high", "last_high", "glitches", "lowest", "highest", "only_value", "lost", "max_gap_us")
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    FIRST_HIGH_FIELD_NUMBER: _ClassVar[int]
    LAST_HIGH_FIELD_NUMBER: _ClassVar[int]
    GLITCHES_FIELD_NUMBER: _ClassVar[int]
    LOWEST_FIELD_NUMBER: _ClassVar[int]
    HIGHEST_FIELD_NUMBER: _ClassVar[int]
    ONLY_VALUE_FIELD_NUMBER: _ClassVar[int]
    LOST_FIELD_NUMBER: _ClassVar[int]
    MAX_GAP_US_FIELD_NUMBER: _ClassVar[int]
    events: int
    first_high: bool
    last_high: bool
    glitches: int
    lowest: float
    highest: float
    only_value: float
    lost: bool
    max_gap_us: int
    def __init__(self, events: _Optional[int] = ..., first_high: _Optional[bool] = ..., last_high: _Optional[bool] = ..., glitches: _Optional[int] = ..., lowest: _Optional[float] = ..., highest: _Optional[float] = ..., only_value: _Optional[float] = ..., lost: _Optional[bool] = ..., max_gap_us: _Optional[int] = ...) -> None: ...

class LaneSummary(_message.Message):
    __slots__ = ("source", "high_before", "columns")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    HIGH_BEFORE_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    source: LaneSourceRef
    high_before: bool
    columns: _containers.RepeatedCompositeFieldContainer[ColumnSummary]
    def __init__(self, source: _Optional[_Union[LaneSourceRef, _Mapping]] = ..., high_before: _Optional[bool] = ..., columns: _Optional[_Iterable[_Union[ColumnSummary, _Mapping]]] = ...) -> None: ...

class LaneSummaryView(_message.Message):
    __slots__ = ("lanes", "position", "from_us", "to_us", "kept_from_us")
    LANES_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    KEPT_FROM_US_FIELD_NUMBER: _ClassVar[int]
    lanes: _containers.RepeatedCompositeFieldContainer[LaneSummary]
    position: ViewPosition
    from_us: int
    to_us: int
    kept_from_us: int
    def __init__(self, lanes: _Optional[_Iterable[_Union[LaneSummary, _Mapping]]] = ..., position: _Optional[_Union[ViewPosition, _Mapping]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., kept_from_us: _Optional[int] = ...) -> None: ...

class PwmChange(_message.Message):
    __slots__ = ("pwm_id", "name", "period_ns", "compare", "reload", "enabled", "polarity", "duty", "leg", "since_ns", "period_start_ns")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PERIOD_NS_FIELD_NUMBER: _ClassVar[int]
    COMPARE_FIELD_NUMBER: _ClassVar[int]
    RELOAD_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    POLARITY_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    LEG_FIELD_NUMBER: _ClassVar[int]
    SINCE_NS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_START_NS_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    name: str
    period_ns: int
    compare: int
    reload: int
    enabled: bool
    polarity: PwmPolarity
    duty: float
    leg: PwmLegState
    since_ns: int
    period_start_ns: int
    def __init__(self, pwm_id: _Optional[int] = ..., name: _Optional[str] = ..., period_ns: _Optional[int] = ..., compare: _Optional[int] = ..., reload: _Optional[int] = ..., enabled: _Optional[bool] = ..., polarity: _Optional[_Union[PwmPolarity, str]] = ..., duty: _Optional[float] = ..., leg: _Optional[_Union[PwmLegState, str]] = ..., since_ns: _Optional[int] = ..., period_start_ns: _Optional[int] = ...) -> None: ...

class PwmView(_message.Message):
    __slots__ = ("pwm_id", "name", "timer", "pin", "output", "alignment", "polarity", "preload", "full_scale", "enabled", "period_ns", "compare", "reload", "duty", "frequency_hz", "mean", "changed_at_us", "text", "state_text", "output_text", "detail_text", "complementary", "complementary_pin", "deadtime_ns", "leg", "leg_text", "since_ns", "period_start_ns")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TIMER_FIELD_NUMBER: _ClassVar[int]
    PIN_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    ALIGNMENT_FIELD_NUMBER: _ClassVar[int]
    POLARITY_FIELD_NUMBER: _ClassVar[int]
    PRELOAD_FIELD_NUMBER: _ClassVar[int]
    FULL_SCALE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PERIOD_NS_FIELD_NUMBER: _ClassVar[int]
    COMPARE_FIELD_NUMBER: _ClassVar[int]
    RELOAD_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_HZ_FIELD_NUMBER: _ClassVar[int]
    MEAN_FIELD_NUMBER: _ClassVar[int]
    CHANGED_AT_US_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    DETAIL_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMPLEMENTARY_FIELD_NUMBER: _ClassVar[int]
    COMPLEMENTARY_PIN_FIELD_NUMBER: _ClassVar[int]
    DEADTIME_NS_FIELD_NUMBER: _ClassVar[int]
    LEG_FIELD_NUMBER: _ClassVar[int]
    LEG_TEXT_FIELD_NUMBER: _ClassVar[int]
    SINCE_NS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_START_NS_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    name: str
    timer: str
    pin: str
    output: str
    alignment: PwmAlignment
    polarity: PwmPolarity
    preload: bool
    full_scale: float
    enabled: bool
    period_ns: int
    compare: int
    reload: int
    duty: float
    frequency_hz: float
    mean: float
    changed_at_us: int
    text: str
    state_text: str
    output_text: str
    detail_text: str
    complementary: bool
    complementary_pin: str
    deadtime_ns: int
    leg: PwmLegState
    leg_text: str
    since_ns: int
    period_start_ns: int
    def __init__(self, pwm_id: _Optional[int] = ..., name: _Optional[str] = ..., timer: _Optional[str] = ..., pin: _Optional[str] = ..., output: _Optional[str] = ..., alignment: _Optional[_Union[PwmAlignment, str]] = ..., polarity: _Optional[_Union[PwmPolarity, str]] = ..., preload: _Optional[bool] = ..., full_scale: _Optional[float] = ..., enabled: _Optional[bool] = ..., period_ns: _Optional[int] = ..., compare: _Optional[int] = ..., reload: _Optional[int] = ..., duty: _Optional[float] = ..., frequency_hz: _Optional[float] = ..., mean: _Optional[float] = ..., changed_at_us: _Optional[int] = ..., text: _Optional[str] = ..., state_text: _Optional[str] = ..., output_text: _Optional[str] = ..., detail_text: _Optional[str] = ..., complementary: _Optional[bool] = ..., complementary_pin: _Optional[str] = ..., deadtime_ns: _Optional[int] = ..., leg: _Optional[_Union[PwmLegState, str]] = ..., leg_text: _Optional[str] = ..., since_ns: _Optional[int] = ..., period_start_ns: _Optional[int] = ...) -> None: ...

class PwmList(_message.Message):
    __slots__ = ("pwms", "state_text")
    PWMS_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    pwms: _containers.RepeatedCompositeFieldContainer[PwmView]
    state_text: str
    def __init__(self, pwms: _Optional[_Iterable[_Union[PwmView, _Mapping]]] = ..., state_text: _Optional[str] = ...) -> None: ...

class PwmMeasureRequest(_message.Message):
    __slots__ = ("pwm_id", "from_us", "to_us")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    from_us: int
    to_us: int
    def __init__(self, pwm_id: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ...) -> None: ...

class PwmMeasurement(_message.Message):
    __slots__ = ("pwm_id", "from_us", "to_us", "measured", "duty", "duty_min", "duty_max", "frequency_hz", "frequency_min_hz", "frequency_max_hz", "high_width_ns", "on_us", "changes", "duty_text", "frequency_text", "high_width_text", "on_text", "text", "note", "leg_text")
    PWM_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    MEASURED_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    DUTY_MIN_FIELD_NUMBER: _ClassVar[int]
    DUTY_MAX_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_HZ_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_MIN_HZ_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_MAX_HZ_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_NS_FIELD_NUMBER: _ClassVar[int]
    ON_US_FIELD_NUMBER: _ClassVar[int]
    CHANGES_FIELD_NUMBER: _ClassVar[int]
    DUTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_TEXT_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_TEXT_FIELD_NUMBER: _ClassVar[int]
    ON_TEXT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    LEG_TEXT_FIELD_NUMBER: _ClassVar[int]
    pwm_id: int
    from_us: int
    to_us: int
    measured: bool
    duty: float
    duty_min: float
    duty_max: float
    frequency_hz: float
    frequency_min_hz: float
    frequency_max_hz: float
    high_width_ns: float
    on_us: int
    changes: int
    duty_text: str
    frequency_text: str
    high_width_text: str
    on_text: str
    text: str
    note: str
    leg_text: str
    def __init__(self, pwm_id: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., measured: _Optional[bool] = ..., duty: _Optional[float] = ..., duty_min: _Optional[float] = ..., duty_max: _Optional[float] = ..., frequency_hz: _Optional[float] = ..., frequency_min_hz: _Optional[float] = ..., frequency_max_hz: _Optional[float] = ..., high_width_ns: _Optional[float] = ..., on_us: _Optional[int] = ..., changes: _Optional[int] = ..., duty_text: _Optional[str] = ..., frequency_text: _Optional[str] = ..., high_width_text: _Optional[str] = ..., on_text: _Optional[str] = ..., text: _Optional[str] = ..., note: _Optional[str] = ..., leg_text: _Optional[str] = ...) -> None: ...

class PinMeasureRequest(_message.Message):
    __slots__ = ("pin_id", "from_us", "to_us", "reference_pin_id", "reference_edge", "edge")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_PIN_ID_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_EDGE_FIELD_NUMBER: _ClassVar[int]
    EDGE_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    from_us: int
    to_us: int
    reference_pin_id: int
    reference_edge: EdgePolarity
    edge: EdgePolarity
    def __init__(self, pin_id: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., reference_pin_id: _Optional[int] = ..., reference_edge: _Optional[_Union[EdgePolarity, str]] = ..., edge: _Optional[_Union[EdgePolarity, str]] = ...) -> None: ...

class PinMeasurement(_message.Message):
    __slots__ = ("pin_id", "from_us", "to_us", "measured", "rising_edges", "falling_edges", "pulses", "high_width_min_us", "high_width_max_us", "high_width_mean_us", "low_width_min_us", "low_width_max_us", "periods", "period_min_us", "period_max_us", "period_mean_us", "frequency_hz", "duty", "high_us", "high_width_text", "period_text", "frequency_text", "duty_text", "text", "note", "reference_pin_id", "delays", "delay_min_us", "delay_max_us", "delay_mean_us", "delays_missed", "delay_text")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    MEASURED_FIELD_NUMBER: _ClassVar[int]
    RISING_EDGES_FIELD_NUMBER: _ClassVar[int]
    FALLING_EDGES_FIELD_NUMBER: _ClassVar[int]
    PULSES_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_MIN_US_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_MAX_US_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_MEAN_US_FIELD_NUMBER: _ClassVar[int]
    LOW_WIDTH_MIN_US_FIELD_NUMBER: _ClassVar[int]
    LOW_WIDTH_MAX_US_FIELD_NUMBER: _ClassVar[int]
    PERIODS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_MIN_US_FIELD_NUMBER: _ClassVar[int]
    PERIOD_MAX_US_FIELD_NUMBER: _ClassVar[int]
    PERIOD_MEAN_US_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_HZ_FIELD_NUMBER: _ClassVar[int]
    DUTY_FIELD_NUMBER: _ClassVar[int]
    HIGH_US_FIELD_NUMBER: _ClassVar[int]
    HIGH_WIDTH_TEXT_FIELD_NUMBER: _ClassVar[int]
    PERIOD_TEXT_FIELD_NUMBER: _ClassVar[int]
    FREQUENCY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DUTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_PIN_ID_FIELD_NUMBER: _ClassVar[int]
    DELAYS_FIELD_NUMBER: _ClassVar[int]
    DELAY_MIN_US_FIELD_NUMBER: _ClassVar[int]
    DELAY_MAX_US_FIELD_NUMBER: _ClassVar[int]
    DELAY_MEAN_US_FIELD_NUMBER: _ClassVar[int]
    DELAYS_MISSED_FIELD_NUMBER: _ClassVar[int]
    DELAY_TEXT_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    from_us: int
    to_us: int
    measured: bool
    rising_edges: int
    falling_edges: int
    pulses: int
    high_width_min_us: int
    high_width_max_us: int
    high_width_mean_us: float
    low_width_min_us: int
    low_width_max_us: int
    periods: int
    period_min_us: int
    period_max_us: int
    period_mean_us: float
    frequency_hz: float
    duty: float
    high_us: int
    high_width_text: str
    period_text: str
    frequency_text: str
    duty_text: str
    text: str
    note: str
    reference_pin_id: int
    delays: int
    delay_min_us: int
    delay_max_us: int
    delay_mean_us: float
    delays_missed: int
    delay_text: str
    def __init__(self, pin_id: _Optional[int] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., measured: _Optional[bool] = ..., rising_edges: _Optional[int] = ..., falling_edges: _Optional[int] = ..., pulses: _Optional[int] = ..., high_width_min_us: _Optional[int] = ..., high_width_max_us: _Optional[int] = ..., high_width_mean_us: _Optional[float] = ..., low_width_min_us: _Optional[int] = ..., low_width_max_us: _Optional[int] = ..., periods: _Optional[int] = ..., period_min_us: _Optional[int] = ..., period_max_us: _Optional[int] = ..., period_mean_us: _Optional[float] = ..., frequency_hz: _Optional[float] = ..., duty: _Optional[float] = ..., high_us: _Optional[int] = ..., high_width_text: _Optional[str] = ..., period_text: _Optional[str] = ..., frequency_text: _Optional[str] = ..., duty_text: _Optional[str] = ..., text: _Optional[str] = ..., note: _Optional[str] = ..., reference_pin_id: _Optional[int] = ..., delays: _Optional[int] = ..., delay_min_us: _Optional[int] = ..., delay_max_us: _Optional[int] = ..., delay_mean_us: _Optional[float] = ..., delays_missed: _Optional[int] = ..., delay_text: _Optional[str] = ...) -> None: ...

class BoardView(_message.Message):
    __slots__ = ("title", "nodes", "edges", "notes", "revision", "revision_text", "empty_text", "schematic_text", "images", "unused_components", "source", "source_text", "schematic_revision")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    REVISION_TEXT_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    SCHEMATIC_TEXT_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    UNUSED_COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SCHEMATIC_REVISION_FIELD_NUMBER: _ClassVar[int]
    title: str
    nodes: _containers.RepeatedCompositeFieldContainer[BoardNode]
    edges: _containers.RepeatedCompositeFieldContainer[BoardEdge]
    notes: _containers.RepeatedCompositeFieldContainer[BoardNote]
    revision: int
    revision_text: str
    empty_text: str
    schematic_text: str
    images: _containers.RepeatedScalarFieldContainer[str]
    unused_components: _containers.RepeatedCompositeFieldContainer[UnusedComponentView]
    source: BoardSource
    source_text: str
    schematic_revision: int
    def __init__(self, title: _Optional[str] = ..., nodes: _Optional[_Iterable[_Union[BoardNode, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[BoardEdge, _Mapping]]] = ..., notes: _Optional[_Iterable[_Union[BoardNote, _Mapping]]] = ..., revision: _Optional[int] = ..., revision_text: _Optional[str] = ..., empty_text: _Optional[str] = ..., schematic_text: _Optional[str] = ..., images: _Optional[_Iterable[str]] = ..., unused_components: _Optional[_Iterable[_Union[UnusedComponentView, _Mapping]]] = ..., source: _Optional[_Union[BoardSource, str]] = ..., source_text: _Optional[str] = ..., schematic_revision: _Optional[int] = ...) -> None: ...

class UnusedComponentView(_message.Message):
    __slots__ = ("component", "text", "toml_text")
    COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    component: str
    text: str
    toml_text: str
    def __init__(self, component: _Optional[str] = ..., text: _Optional[str] = ..., toml_text: _Optional[str] = ...) -> None: ...

class BoardNote(_message.Message):
    __slots__ = ("text", "node_key")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    text: str
    node_key: str
    def __init__(self, text: _Optional[str] = ..., node_key: _Optional[str] = ...) -> None: ...

class BoardNode(_message.Message):
    __slots__ = ("key", "kind", "parent_key", "title", "subtitle", "bus_kind", "runtime_id", "registered", "unregistered_text", "hand_wired", "hand_wired_text", "is_input", "graph_can_drive", "graph_can_read", "drive_text", "hover_text", "driven_by_text", "driven_by_node_key", "read_by", "read_by_text", "reference_text", "reference_node_key", "endpoint_node_keys", "second_driver_text", "empty_text", "joined_text", "join_hint_text", "breakout_text", "part_ref", "part_text", "pin_number", "part_origin", "group_key", "images", "definition_place", "owner_key", "outside_image", "outside_image_text", "package_text")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MCU: _ClassVar[BoardNode.Kind]
        PERIPHERAL: _ClassVar[BoardNode.Kind]
        BUS: _ClassVar[BoardNode.Kind]
        DEVICE: _ClassVar[BoardNode.Kind]
        PIN: _ClassVar[BoardNode.Kind]
        CHANNEL: _ClassVar[BoardNode.Kind]
        SOURCE: _ClassVar[BoardNode.Kind]
        DMA: _ClassVar[BoardNode.Kind]
        PWM: _ClassVar[BoardNode.Kind]
        PEER: _ClassVar[BoardNode.Kind]
        HOST: _ClassVar[BoardNode.Kind]
        PART: _ClassVar[BoardNode.Kind]
    MCU: BoardNode.Kind
    PERIPHERAL: BoardNode.Kind
    BUS: BoardNode.Kind
    DEVICE: BoardNode.Kind
    PIN: BoardNode.Kind
    CHANNEL: BoardNode.Kind
    SOURCE: BoardNode.Kind
    DMA: BoardNode.Kind
    PWM: BoardNode.Kind
    PEER: BoardNode.Kind
    HOST: BoardNode.Kind
    PART: BoardNode.Kind
    KEY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PARENT_KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SUBTITLE_FIELD_NUMBER: _ClassVar[int]
    BUS_KIND_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_ID_FIELD_NUMBER: _ClassVar[int]
    REGISTERED_FIELD_NUMBER: _ClassVar[int]
    UNREGISTERED_TEXT_FIELD_NUMBER: _ClassVar[int]
    HAND_WIRED_FIELD_NUMBER: _ClassVar[int]
    HAND_WIRED_TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_INPUT_FIELD_NUMBER: _ClassVar[int]
    GRAPH_CAN_DRIVE_FIELD_NUMBER: _ClassVar[int]
    GRAPH_CAN_READ_FIELD_NUMBER: _ClassVar[int]
    DRIVE_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    DRIVEN_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    DRIVEN_BY_NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    READ_BY_FIELD_NUMBER: _ClassVar[int]
    READ_BY_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_NODE_KEYS_FIELD_NUMBER: _ClassVar[int]
    SECOND_DRIVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    JOINED_TEXT_FIELD_NUMBER: _ClassVar[int]
    JOIN_HINT_TEXT_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_REF_FIELD_NUMBER: _ClassVar[int]
    PART_TEXT_FIELD_NUMBER: _ClassVar[int]
    PIN_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PART_ORIGIN_FIELD_NUMBER: _ClassVar[int]
    GROUP_KEY_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_PLACE_FIELD_NUMBER: _ClassVar[int]
    OWNER_KEY_FIELD_NUMBER: _ClassVar[int]
    OUTSIDE_IMAGE_FIELD_NUMBER: _ClassVar[int]
    OUTSIDE_IMAGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    key: str
    kind: BoardNode.Kind
    parent_key: str
    title: str
    subtitle: str
    bus_kind: str
    runtime_id: int
    registered: bool
    unregistered_text: str
    hand_wired: bool
    hand_wired_text: str
    is_input: bool
    graph_can_drive: bool
    graph_can_read: bool
    drive_text: str
    hover_text: str
    driven_by_text: str
    driven_by_node_key: str
    read_by: _containers.RepeatedCompositeFieldContainer[BoardGraphRef]
    read_by_text: str
    reference_text: str
    reference_node_key: str
    endpoint_node_keys: _containers.RepeatedScalarFieldContainer[str]
    second_driver_text: str
    empty_text: str
    joined_text: str
    join_hint_text: str
    breakout_text: str
    part_ref: str
    part_text: str
    pin_number: str
    part_origin: PartOrigin
    group_key: str
    images: _containers.RepeatedScalarFieldContainer[str]
    definition_place: CodePlace
    owner_key: str
    outside_image: bool
    outside_image_text: str
    package_text: str
    def __init__(self, key: _Optional[str] = ..., kind: _Optional[_Union[BoardNode.Kind, str]] = ..., parent_key: _Optional[str] = ..., title: _Optional[str] = ..., subtitle: _Optional[str] = ..., bus_kind: _Optional[str] = ..., runtime_id: _Optional[int] = ..., registered: _Optional[bool] = ..., unregistered_text: _Optional[str] = ..., hand_wired: _Optional[bool] = ..., hand_wired_text: _Optional[str] = ..., is_input: _Optional[bool] = ..., graph_can_drive: _Optional[bool] = ..., graph_can_read: _Optional[bool] = ..., drive_text: _Optional[str] = ..., hover_text: _Optional[str] = ..., driven_by_text: _Optional[str] = ..., driven_by_node_key: _Optional[str] = ..., read_by: _Optional[_Iterable[_Union[BoardGraphRef, _Mapping]]] = ..., read_by_text: _Optional[str] = ..., reference_text: _Optional[str] = ..., reference_node_key: _Optional[str] = ..., endpoint_node_keys: _Optional[_Iterable[str]] = ..., second_driver_text: _Optional[str] = ..., empty_text: _Optional[str] = ..., joined_text: _Optional[str] = ..., join_hint_text: _Optional[str] = ..., breakout_text: _Optional[str] = ..., part_ref: _Optional[str] = ..., part_text: _Optional[str] = ..., pin_number: _Optional[str] = ..., part_origin: _Optional[_Union[PartOrigin, str]] = ..., group_key: _Optional[str] = ..., images: _Optional[_Iterable[str]] = ..., definition_place: _Optional[_Union[CodePlace, _Mapping]] = ..., owner_key: _Optional[str] = ..., outside_image: _Optional[bool] = ..., outside_image_text: _Optional[str] = ..., package_text: _Optional[str] = ...) -> None: ...

class BoardGraphRef(_message.Message):
    __slots__ = ("text", "node_key", "probe")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    PROBE_FIELD_NUMBER: _ClassVar[int]
    text: str
    node_key: str
    probe: str
    def __init__(self, text: _Optional[str] = ..., node_key: _Optional[str] = ..., probe: _Optional[str] = ...) -> None: ...

class BoardEdge(_message.Message):
    __slots__ = ("from_key", "to_key", "kind", "text", "dashed", "hover_text", "net_name")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        ON_BUS: _ClassVar[BoardEdge.Kind]
        LINE_TO_PIN: _ClassVar[BoardEdge.Kind]
        LINE_TO_SOURCE: _ClassVar[BoardEdge.Kind]
        INPUT_FROM_PIN: _ClassVar[BoardEdge.Kind]
        ANALOG_OUT: _ClassVar[BoardEdge.Kind]
        SAMPLES: _ClassVar[BoardEdge.Kind]
        STREAM: _ClassVar[BoardEdge.Kind]
        DMA_ON_BUS: _ClassVar[BoardEdge.Kind]
        SOURCE_ON_PIN: _ClassVar[BoardEdge.Kind]
        PWM_ON_PIN: _ClassVar[BoardEdge.Kind]
        PART_DRIVES: _ClassVar[BoardEdge.Kind]
        PART_READS: _ClassVar[BoardEdge.Kind]
        NET: _ClassVar[BoardEdge.Kind]
        PIN_TO_PEER: _ClassVar[BoardEdge.Kind]
    ON_BUS: BoardEdge.Kind
    LINE_TO_PIN: BoardEdge.Kind
    LINE_TO_SOURCE: BoardEdge.Kind
    INPUT_FROM_PIN: BoardEdge.Kind
    ANALOG_OUT: BoardEdge.Kind
    SAMPLES: BoardEdge.Kind
    STREAM: BoardEdge.Kind
    DMA_ON_BUS: BoardEdge.Kind
    SOURCE_ON_PIN: BoardEdge.Kind
    PWM_ON_PIN: BoardEdge.Kind
    PART_DRIVES: BoardEdge.Kind
    PART_READS: BoardEdge.Kind
    NET: BoardEdge.Kind
    PIN_TO_PEER: BoardEdge.Kind
    FROM_KEY_FIELD_NUMBER: _ClassVar[int]
    TO_KEY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DASHED_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    NET_NAME_FIELD_NUMBER: _ClassVar[int]
    from_key: str
    to_key: str
    kind: BoardEdge.Kind
    text: str
    dashed: bool
    hover_text: str
    net_name: str
    def __init__(self, from_key: _Optional[str] = ..., to_key: _Optional[str] = ..., kind: _Optional[_Union[BoardEdge.Kind, str]] = ..., text: _Optional[str] = ..., dashed: _Optional[bool] = ..., hover_text: _Optional[str] = ..., net_name: _Optional[str] = ...) -> None: ...

class SchematicFindingFilter(_message.Message):
    __slots__ = ("hints",)
    HINTS_FIELD_NUMBER: _ClassVar[int]
    hints: bool
    def __init__(self, hints: _Optional[bool] = ...) -> None: ...

class SchematicFindingList(_message.Message):
    __slots__ = ("header_text", "pins_source_text", "findings", "empty_text", "revision")
    HEADER_TEXT_FIELD_NUMBER: _ClassVar[int]
    PINS_SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    header_text: str
    pins_source_text: str
    findings: _containers.RepeatedCompositeFieldContainer[SchematicFinding]
    empty_text: str
    revision: int
    def __init__(self, header_text: _Optional[str] = ..., pins_source_text: _Optional[str] = ..., findings: _Optional[_Iterable[_Union[SchematicFinding, _Mapping]]] = ..., empty_text: _Optional[str] = ..., revision: _Optional[int] = ...) -> None: ...

class SchematicFinding(_message.Message):
    __slots__ = ("key", "check", "text", "part_ref", "pin_name", "net_name", "node_key", "definition_place", "is_hint")
    KEY_FIELD_NUMBER: _ClassVar[int]
    CHECK_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_REF_FIELD_NUMBER: _ClassVar[int]
    PIN_NAME_FIELD_NUMBER: _ClassVar[int]
    NET_NAME_FIELD_NUMBER: _ClassVar[int]
    NODE_KEY_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_PLACE_FIELD_NUMBER: _ClassVar[int]
    IS_HINT_FIELD_NUMBER: _ClassVar[int]
    key: str
    check: str
    text: str
    part_ref: str
    pin_name: str
    net_name: str
    node_key: str
    definition_place: CodePlace
    is_hint: bool
    def __init__(self, key: _Optional[str] = ..., check: _Optional[str] = ..., text: _Optional[str] = ..., part_ref: _Optional[str] = ..., pin_name: _Optional[str] = ..., net_name: _Optional[str] = ..., node_key: _Optional[str] = ..., definition_place: _Optional[_Union[CodePlace, _Mapping]] = ..., is_hint: _Optional[bool] = ...) -> None: ...

class BoardState(_message.Message):
    __slots__ = ("revision", "sim_us", "nodes", "edges")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    revision: int
    sim_us: int
    nodes: _containers.RepeatedCompositeFieldContainer[BoardNodeState]
    edges: _containers.RepeatedCompositeFieldContainer[BoardEdgeState]
    def __init__(self, revision: _Optional[int] = ..., sim_us: _Optional[int] = ..., nodes: _Optional[_Iterable[_Union[BoardNodeState, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[BoardEdgeState, _Mapping]]] = ...) -> None: ...

class BoardNodeState(_message.Message):
    __slots__ = ("key", "state_text", "active", "fault", "fault_text", "driver_off", "reference_state_text", "value", "exchanges", "last_us", "frames_text")
    KEY_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    DRIVER_OFF_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    EXCHANGES_FIELD_NUMBER: _ClassVar[int]
    LAST_US_FIELD_NUMBER: _ClassVar[int]
    FRAMES_TEXT_FIELD_NUMBER: _ClassVar[int]
    key: str
    state_text: str
    active: bool
    fault: bool
    fault_text: str
    driver_off: bool
    reference_state_text: str
    value: float
    exchanges: int
    last_us: int
    frames_text: str
    def __init__(self, key: _Optional[str] = ..., state_text: _Optional[str] = ..., active: _Optional[bool] = ..., fault: _Optional[bool] = ..., fault_text: _Optional[str] = ..., driver_off: _Optional[bool] = ..., reference_state_text: _Optional[str] = ..., value: _Optional[float] = ..., exchanges: _Optional[int] = ..., last_us: _Optional[int] = ..., frames_text: _Optional[str] = ...) -> None: ...

class BoardEdgeState(_message.Message):
    __slots__ = ("from_key", "to_key", "state_text", "active", "fault", "fault_text", "hover_text", "exchanges", "unanswered", "last_us")
    FROM_KEY_FIELD_NUMBER: _ClassVar[int]
    TO_KEY_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    EXCHANGES_FIELD_NUMBER: _ClassVar[int]
    UNANSWERED_FIELD_NUMBER: _ClassVar[int]
    LAST_US_FIELD_NUMBER: _ClassVar[int]
    from_key: str
    to_key: str
    state_text: str
    active: bool
    fault: bool
    fault_text: str
    hover_text: str
    exchanges: int
    unanswered: int
    last_us: int
    def __init__(self, from_key: _Optional[str] = ..., to_key: _Optional[str] = ..., state_text: _Optional[str] = ..., active: _Optional[bool] = ..., fault: _Optional[bool] = ..., fault_text: _Optional[str] = ..., hover_text: _Optional[str] = ..., exchanges: _Optional[int] = ..., unanswered: _Optional[int] = ..., last_us: _Optional[int] = ...) -> None: ...

class JoinCandidatesRequest(_message.Message):
    __slots__ = ("bus_id", "kind", "uart_port", "pin_id", "delay_us")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    DELAY_US_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    kind: JoinKind
    uart_port: int
    pin_id: int
    delay_us: int
    def __init__(self, bus_id: _Optional[int] = ..., kind: _Optional[_Union[JoinKind, str]] = ..., uart_port: _Optional[int] = ..., pin_id: _Optional[int] = ..., delay_us: _Optional[int] = ...) -> None: ...

class JoinPinChoice(_message.Message):
    __slots__ = ("pin_id", "label", "is_input", "preselected", "reason_text")
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    IS_INPUT_FIELD_NUMBER: _ClassVar[int]
    PRESELECTED_FIELD_NUMBER: _ClassVar[int]
    REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    pin_id: int
    label: str
    is_input: bool
    preselected: bool
    reason_text: str
    def __init__(self, pin_id: _Optional[int] = ..., label: _Optional[str] = ..., is_input: _Optional[bool] = ..., preselected: _Optional[bool] = ..., reason_text: _Optional[str] = ...) -> None: ...

class JoinCandidates(_message.Message):
    __slots__ = ("title", "candidates", "speed_text")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    SPEED_TEXT_FIELD_NUMBER: _ClassVar[int]
    title: str
    candidates: _containers.RepeatedCompositeFieldContainer[JoinCandidate]
    speed_text: str
    def __init__(self, title: _Optional[str] = ..., candidates: _Optional[_Iterable[_Union[JoinCandidate, _Mapping]]] = ..., speed_text: _Optional[str] = ...) -> None: ...

class JoinCandidate(_message.Message):
    __slots__ = ("instance_id", "address", "firmware_name", "definition_path", "joinable", "reason_text", "buses", "joining_text", "bench_name", "pins")
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_NAME_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_PATH_FIELD_NUMBER: _ClassVar[int]
    JOINABLE_FIELD_NUMBER: _ClassVar[int]
    REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    BUSES_FIELD_NUMBER: _ClassVar[int]
    JOINING_TEXT_FIELD_NUMBER: _ClassVar[int]
    BENCH_NAME_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    instance_id: str
    address: str
    firmware_name: str
    definition_path: str
    joinable: bool
    reason_text: str
    buses: _containers.RepeatedCompositeFieldContainer[JoinBusChoice]
    joining_text: str
    bench_name: str
    pins: _containers.RepeatedCompositeFieldContainer[JoinPinChoice]
    def __init__(self, instance_id: _Optional[str] = ..., address: _Optional[str] = ..., firmware_name: _Optional[str] = ..., definition_path: _Optional[str] = ..., joinable: _Optional[bool] = ..., reason_text: _Optional[str] = ..., buses: _Optional[_Iterable[_Union[JoinBusChoice, _Mapping]]] = ..., joining_text: _Optional[str] = ..., bench_name: _Optional[str] = ..., pins: _Optional[_Iterable[_Union[JoinPinChoice, _Mapping]]] = ...) -> None: ...

class JoinBusChoice(_message.Message):
    __slots__ = ("bus_id", "label", "text", "bitrate", "preselected", "mismatch_text", "uart_port", "format_text")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    BITRATE_FIELD_NUMBER: _ClassVar[int]
    PRESELECTED_FIELD_NUMBER: _ClassVar[int]
    MISMATCH_TEXT_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    FORMAT_TEXT_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    label: str
    text: str
    bitrate: int
    preselected: bool
    mismatch_text: str
    uart_port: int
    format_text: str
    def __init__(self, bus_id: _Optional[int] = ..., label: _Optional[str] = ..., text: _Optional[str] = ..., bitrate: _Optional[int] = ..., preselected: _Optional[bool] = ..., mismatch_text: _Optional[str] = ..., uart_port: _Optional[int] = ..., format_text: _Optional[str] = ...) -> None: ...

class JoinRequest(_message.Message):
    __slots__ = ("bus_id", "peer_instance_id", "peer_bus_id", "kind", "uart_port", "peer_uart_port", "pin_id", "peer_pin_id", "delay_us")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    PEER_INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    PEER_BUS_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    PEER_UART_PORT_FIELD_NUMBER: _ClassVar[int]
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    PEER_PIN_ID_FIELD_NUMBER: _ClassVar[int]
    DELAY_US_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    peer_instance_id: str
    peer_bus_id: int
    kind: JoinKind
    uart_port: int
    peer_uart_port: int
    pin_id: int
    peer_pin_id: int
    delay_us: int
    def __init__(self, bus_id: _Optional[int] = ..., peer_instance_id: _Optional[str] = ..., peer_bus_id: _Optional[int] = ..., kind: _Optional[_Union[JoinKind, str]] = ..., uart_port: _Optional[int] = ..., peer_uart_port: _Optional[int] = ..., pin_id: _Optional[int] = ..., peer_pin_id: _Optional[int] = ..., delay_us: _Optional[int] = ...) -> None: ...

class BenchChange(_message.Message):
    __slots__ = ("mode", "loose_quantum_us", "join", "delay_us", "remove")
    MODE_FIELD_NUMBER: _ClassVar[int]
    LOOSE_QUANTUM_US_FIELD_NUMBER: _ClassVar[int]
    JOIN_FIELD_NUMBER: _ClassVar[int]
    DELAY_US_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    mode: BenchMode
    loose_quantum_us: int
    join: str
    delay_us: int
    remove: bool
    def __init__(self, mode: _Optional[_Union[BenchMode, str]] = ..., loose_quantum_us: _Optional[int] = ..., join: _Optional[str] = ..., delay_us: _Optional[int] = ..., remove: _Optional[bool] = ...) -> None: ...

class BenchPinWire(_message.Message):
    __slots__ = ("join", "from_device", "from_pin_id", "from_pin", "to_device", "to_pin_id", "to_pin", "delay_us", "delay_text", "outgoing", "level_text", "edges", "text", "hover_text")
    JOIN_FIELD_NUMBER: _ClassVar[int]
    FROM_DEVICE_FIELD_NUMBER: _ClassVar[int]
    FROM_PIN_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_PIN_FIELD_NUMBER: _ClassVar[int]
    TO_DEVICE_FIELD_NUMBER: _ClassVar[int]
    TO_PIN_ID_FIELD_NUMBER: _ClassVar[int]
    TO_PIN_FIELD_NUMBER: _ClassVar[int]
    DELAY_US_FIELD_NUMBER: _ClassVar[int]
    DELAY_TEXT_FIELD_NUMBER: _ClassVar[int]
    OUTGOING_FIELD_NUMBER: _ClassVar[int]
    LEVEL_TEXT_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    join: str
    from_device: str
    from_pin_id: int
    from_pin: str
    to_device: str
    to_pin_id: int
    to_pin: str
    delay_us: int
    delay_text: str
    outgoing: bool
    level_text: str
    edges: int
    text: str
    hover_text: str
    def __init__(self, join: _Optional[str] = ..., from_device: _Optional[str] = ..., from_pin_id: _Optional[int] = ..., from_pin: _Optional[str] = ..., to_device: _Optional[str] = ..., to_pin_id: _Optional[int] = ..., to_pin: _Optional[str] = ..., delay_us: _Optional[int] = ..., delay_text: _Optional[str] = ..., outgoing: _Optional[bool] = ..., level_text: _Optional[str] = ..., edges: _Optional[int] = ..., text: _Optional[str] = ..., hover_text: _Optional[str] = ...) -> None: ...

class BenchBoardView(_message.Message):
    __slots__ = ("revision", "title", "now_text", "cards", "rails", "wires", "empty_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    NOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    CARDS_FIELD_NUMBER: _ClassVar[int]
    RAILS_FIELD_NUMBER: _ClassVar[int]
    WIRES_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    title: str
    now_text: str
    cards: _containers.RepeatedCompositeFieldContainer[BenchCard]
    rails: _containers.RepeatedCompositeFieldContainer[BenchRail]
    wires: _containers.RepeatedCompositeFieldContainer[BenchPinWire]
    empty_text: str
    def __init__(self, revision: _Optional[int] = ..., title: _Optional[str] = ..., now_text: _Optional[str] = ..., cards: _Optional[_Iterable[_Union[BenchCard, _Mapping]]] = ..., rails: _Optional[_Iterable[_Union[BenchRail, _Mapping]]] = ..., wires: _Optional[_Iterable[_Union[BenchPinWire, _Mapping]]] = ..., empty_text: _Optional[str] = ...) -> None: ...

class BenchCard(_message.Message):
    __slots__ = ("device", "mcu", "index", "this_device", "leader", "where_text", "windows", "state_text", "fault", "cost_text", "hover_text", "ports")
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    MCU_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    THIS_DEVICE_FIELD_NUMBER: _ClassVar[int]
    LEADER_FIELD_NUMBER: _ClassVar[int]
    WHERE_TEXT_FIELD_NUMBER: _ClassVar[int]
    WINDOWS_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    COST_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    PORTS_FIELD_NUMBER: _ClassVar[int]
    device: str
    mcu: str
    index: int
    this_device: bool
    leader: bool
    where_text: str
    windows: int
    state_text: str
    fault: bool
    cost_text: str
    hover_text: str
    ports: _containers.RepeatedCompositeFieldContainer[BenchCardPort]
    def __init__(self, device: _Optional[str] = ..., mcu: _Optional[str] = ..., index: _Optional[int] = ..., this_device: _Optional[bool] = ..., leader: _Optional[bool] = ..., where_text: _Optional[str] = ..., windows: _Optional[int] = ..., state_text: _Optional[str] = ..., fault: _Optional[bool] = ..., cost_text: _Optional[str] = ..., hover_text: _Optional[str] = ..., ports: _Optional[_Iterable[_Union[BenchCardPort, _Mapping]]] = ...) -> None: ...

class BenchCardPort(_message.Message):
    __slots__ = ("key", "label", "is_input", "level_text", "joined")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    IS_INPUT_FIELD_NUMBER: _ClassVar[int]
    LEVEL_TEXT_FIELD_NUMBER: _ClassVar[int]
    JOINED_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    is_input: bool
    level_text: str
    joined: bool
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., is_input: _Optional[bool] = ..., level_text: _Optional[str] = ..., joined: _Optional[bool] = ...) -> None: ...

class BenchRail(_message.Message):
    __slots__ = ("join", "kind", "title", "taps", "traffic_text", "hover_text")
    JOIN_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TAPS_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    join: str
    kind: JoinKind
    title: str
    taps: _containers.RepeatedCompositeFieldContainer[BenchTap]
    traffic_text: str
    hover_text: str
    def __init__(self, join: _Optional[str] = ..., kind: _Optional[_Union[JoinKind, str]] = ..., title: _Optional[str] = ..., taps: _Optional[_Iterable[_Union[BenchTap, _Mapping]]] = ..., traffic_text: _Optional[str] = ..., hover_text: _Optional[str] = ...) -> None: ...

class BenchTap(_message.Message):
    __slots__ = ("device", "port_key", "text", "host", "hover_text")
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    PORT_KEY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    device: str
    port_key: str
    text: str
    host: bool
    hover_text: str
    def __init__(self, device: _Optional[str] = ..., port_key: _Optional[str] = ..., text: _Optional[str] = ..., host: _Optional[bool] = ..., hover_text: _Optional[str] = ...) -> None: ...

class BenchState(_message.Message):
    __slots__ = ("revision", "revision_text", "phase", "name", "title", "devices", "buses", "waiting_for_text", "waiting_share_text", "failed_text", "step_text", "restart_text", "marks", "file_path", "mode", "quantum_us", "mode_text", "speed_text", "wires", "traffic_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    REVISION_TEXT_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    BUSES_FIELD_NUMBER: _ClassVar[int]
    WAITING_FOR_TEXT_FIELD_NUMBER: _ClassVar[int]
    WAITING_SHARE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAILED_TEXT_FIELD_NUMBER: _ClassVar[int]
    STEP_TEXT_FIELD_NUMBER: _ClassVar[int]
    RESTART_TEXT_FIELD_NUMBER: _ClassVar[int]
    MARKS_FIELD_NUMBER: _ClassVar[int]
    FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    QUANTUM_US_FIELD_NUMBER: _ClassVar[int]
    MODE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SPEED_TEXT_FIELD_NUMBER: _ClassVar[int]
    WIRES_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    revision_text: str
    phase: BenchPhase
    name: str
    title: str
    devices: _containers.RepeatedCompositeFieldContainer[BenchDevice]
    buses: _containers.RepeatedCompositeFieldContainer[JoinedBus]
    waiting_for_text: str
    waiting_share_text: str
    failed_text: str
    step_text: str
    restart_text: str
    marks: _containers.RepeatedCompositeFieldContainer[BenchMark]
    file_path: str
    mode: BenchMode
    quantum_us: int
    mode_text: str
    speed_text: str
    wires: _containers.RepeatedCompositeFieldContainer[BenchPinWire]
    traffic_text: str
    def __init__(self, revision: _Optional[int] = ..., revision_text: _Optional[str] = ..., phase: _Optional[_Union[BenchPhase, str]] = ..., name: _Optional[str] = ..., title: _Optional[str] = ..., devices: _Optional[_Iterable[_Union[BenchDevice, _Mapping]]] = ..., buses: _Optional[_Iterable[_Union[JoinedBus, _Mapping]]] = ..., waiting_for_text: _Optional[str] = ..., waiting_share_text: _Optional[str] = ..., failed_text: _Optional[str] = ..., step_text: _Optional[str] = ..., restart_text: _Optional[str] = ..., marks: _Optional[_Iterable[_Union[BenchMark, _Mapping]]] = ..., file_path: _Optional[str] = ..., mode: _Optional[_Union[BenchMode, str]] = ..., quantum_us: _Optional[int] = ..., mode_text: _Optional[str] = ..., speed_text: _Optional[str] = ..., wires: _Optional[_Iterable[_Union[BenchPinWire, _Mapping]]] = ..., traffic_text: _Optional[str] = ...) -> None: ...

class BenchDevice(_message.Message):
    __slots__ = ("name", "mcu", "where_text", "state_text", "now_us", "now_text", "leader", "this_device", "address", "index", "fault", "hover_text", "windows", "cost_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MCU_FIELD_NUMBER: _ClassVar[int]
    WHERE_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOW_US_FIELD_NUMBER: _ClassVar[int]
    NOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    LEADER_FIELD_NUMBER: _ClassVar[int]
    THIS_DEVICE_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    WINDOWS_FIELD_NUMBER: _ClassVar[int]
    COST_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    mcu: str
    where_text: str
    state_text: str
    now_us: int
    now_text: str
    leader: bool
    this_device: bool
    address: str
    index: int
    fault: bool
    hover_text: str
    windows: int
    cost_text: str
    def __init__(self, name: _Optional[str] = ..., mcu: _Optional[str] = ..., where_text: _Optional[str] = ..., state_text: _Optional[str] = ..., now_us: _Optional[int] = ..., now_text: _Optional[str] = ..., leader: _Optional[bool] = ..., this_device: _Optional[bool] = ..., address: _Optional[str] = ..., index: _Optional[int] = ..., fault: _Optional[bool] = ..., hover_text: _Optional[str] = ..., windows: _Optional[int] = ..., cost_text: _Optional[str] = ...) -> None: ...

class JoinedBus(_message.Message):
    __slots__ = ("bus_id", "label", "join", "peers_text", "bitrate", "frames", "text", "kind", "uart_port", "late_frames", "late_text", "host_text")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    JOIN_FIELD_NUMBER: _ClassVar[int]
    PEERS_TEXT_FIELD_NUMBER: _ClassVar[int]
    BITRATE_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    LATE_FRAMES_FIELD_NUMBER: _ClassVar[int]
    LATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOST_TEXT_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    label: str
    join: str
    peers_text: str
    bitrate: int
    frames: int
    text: str
    kind: JoinKind
    uart_port: int
    late_frames: int
    late_text: str
    host_text: str
    def __init__(self, bus_id: _Optional[int] = ..., label: _Optional[str] = ..., join: _Optional[str] = ..., peers_text: _Optional[str] = ..., bitrate: _Optional[int] = ..., frames: _Optional[int] = ..., text: _Optional[str] = ..., kind: _Optional[_Union[JoinKind, str]] = ..., uart_port: _Optional[int] = ..., late_frames: _Optional[int] = ..., late_text: _Optional[str] = ..., host_text: _Optional[str] = ...) -> None: ...

class BenchMark(_message.Message):
    __slots__ = ("sim_us", "device", "life", "text")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    LIFE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    device: str
    life: int
    text: str
    def __init__(self, sim_us: _Optional[int] = ..., device: _Optional[str] = ..., life: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class BreakoutKindsRequest(_message.Message):
    __slots__ = ("bus_id", "uart_port")
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    bus_id: int
    uart_port: int
    def __init__(self, bus_id: _Optional[int] = ..., uart_port: _Optional[int] = ...) -> None: ...

class BreakoutKinds(_message.Message):
    __slots__ = ("title", "bus_id", "bus_label", "uart_port", "kinds", "ports", "overflow_text", "footer_text", "existing_breakout_id", "existing_text")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_LABEL_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    PORTS_FIELD_NUMBER: _ClassVar[int]
    OVERFLOW_TEXT_FIELD_NUMBER: _ClassVar[int]
    FOOTER_TEXT_FIELD_NUMBER: _ClassVar[int]
    EXISTING_BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    EXISTING_TEXT_FIELD_NUMBER: _ClassVar[int]
    title: str
    bus_id: int
    bus_label: str
    uart_port: int
    kinds: _containers.RepeatedCompositeFieldContainer[BreakoutKindOption]
    ports: _containers.RepeatedCompositeFieldContainer[HostPort]
    overflow_text: str
    footer_text: str
    existing_breakout_id: int
    existing_text: str
    def __init__(self, title: _Optional[str] = ..., bus_id: _Optional[int] = ..., bus_label: _Optional[str] = ..., uart_port: _Optional[int] = ..., kinds: _Optional[_Iterable[_Union[BreakoutKindOption, _Mapping]]] = ..., ports: _Optional[_Iterable[_Union[HostPort, _Mapping]]] = ..., overflow_text: _Optional[str] = ..., footer_text: _Optional[str] = ..., existing_breakout_id: _Optional[int] = ..., existing_text: _Optional[str] = ...) -> None: ...

class BreakoutKindOption(_message.Message):
    __slots__ = ("kind", "name_text", "description_text", "available", "reason_text", "guide_url", "licence_text", "overflows", "preselected", "number_text", "protocols", "preselected_protocol")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_TEXT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    GUIDE_URL_FIELD_NUMBER: _ClassVar[int]
    LICENCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    OVERFLOWS_FIELD_NUMBER: _ClassVar[int]
    PRESELECTED_FIELD_NUMBER: _ClassVar[int]
    NUMBER_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROTOCOLS_FIELD_NUMBER: _ClassVar[int]
    PRESELECTED_PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    kind: BreakoutKind
    name_text: str
    description_text: str
    available: bool
    reason_text: str
    guide_url: str
    licence_text: str
    overflows: _containers.RepeatedScalarFieldContainer[BreakoutOverflow]
    preselected: bool
    number_text: str
    protocols: _containers.RepeatedScalarFieldContainer[BreakoutProtocol]
    preselected_protocol: BreakoutProtocol
    def __init__(self, kind: _Optional[_Union[BreakoutKind, str]] = ..., name_text: _Optional[str] = ..., description_text: _Optional[str] = ..., available: _Optional[bool] = ..., reason_text: _Optional[str] = ..., guide_url: _Optional[str] = ..., licence_text: _Optional[str] = ..., overflows: _Optional[_Iterable[_Union[BreakoutOverflow, str]]] = ..., preselected: _Optional[bool] = ..., number_text: _Optional[str] = ..., protocols: _Optional[_Iterable[_Union[BreakoutProtocol, str]]] = ..., preselected_protocol: _Optional[_Union[BreakoutProtocol, str]] = ...) -> None: ...

class HostPort(_message.Message):
    __slots__ = ("kind", "name", "partner", "state_text", "free", "real", "preselected")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARTNER_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    FREE_FIELD_NUMBER: _ClassVar[int]
    REAL_FIELD_NUMBER: _ClassVar[int]
    PRESELECTED_FIELD_NUMBER: _ClassVar[int]
    kind: BreakoutKind
    name: str
    partner: str
    state_text: str
    free: bool
    real: bool
    preselected: bool
    def __init__(self, kind: _Optional[_Union[BreakoutKind, str]] = ..., name: _Optional[str] = ..., partner: _Optional[str] = ..., state_text: _Optional[str] = ..., free: _Optional[bool] = ..., real: _Optional[bool] = ..., preselected: _Optional[bool] = ...) -> None: ...

class BreakoutRequest(_message.Message):
    __slots__ = ("breakout_id", "bus_id", "uart_port", "kind", "port", "number", "link", "overflow", "when", "protocol", "peer")
    BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PORT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    OVERFLOW_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    PEER_FIELD_NUMBER: _ClassVar[int]
    breakout_id: int
    bus_id: int
    uart_port: int
    kind: BreakoutKind
    port: str
    number: int
    link: str
    overflow: BreakoutOverflow
    when: When
    protocol: BreakoutProtocol
    peer: str
    def __init__(self, breakout_id: _Optional[int] = ..., bus_id: _Optional[int] = ..., uart_port: _Optional[int] = ..., kind: _Optional[_Union[BreakoutKind, str]] = ..., port: _Optional[str] = ..., number: _Optional[int] = ..., link: _Optional[str] = ..., overflow: _Optional[_Union[BreakoutOverflow, str]] = ..., when: _Optional[_Union[When, _Mapping]] = ..., protocol: _Optional[_Union[BreakoutProtocol, str]] = ..., peer: _Optional[str] = ...) -> None: ...

class CloseBreakoutRequest(_message.Message):
    __slots__ = ("breakout_id", "when")
    BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    WHEN_FIELD_NUMBER: _ClassVar[int]
    breakout_id: int
    when: When
    def __init__(self, breakout_id: _Optional[int] = ..., when: _Optional[_Union[When, _Mapping]] = ...) -> None: ...

class BreakoutReply(_message.Message):
    __slots__ = ("ack", "breakout", "notice_text")
    ACK_FIELD_NUMBER: _ClassVar[int]
    BREAKOUT_FIELD_NUMBER: _ClassVar[int]
    NOTICE_TEXT_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    breakout: BreakoutView
    notice_text: str
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., breakout: _Optional[_Union[BreakoutView, _Mapping]] = ..., notice_text: _Optional[str] = ...) -> None: ...

class BreakoutsState(_message.Message):
    __slots__ = ("revision", "breakouts")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    BREAKOUTS_FIELD_NUMBER: _ClassVar[int]
    revision: int
    breakouts: _containers.RepeatedCompositeFieldContainer[BreakoutView]
    def __init__(self, revision: _Optional[int] = ..., breakouts: _Optional[_Iterable[_Union[BreakoutView, _Mapping]]] = ...) -> None: ...

class BreakoutView(_message.Message):
    __slots__ = ("breakout_id", "bus_id", "bus_label", "uart_port", "bus_kind", "kind", "overflow", "origin", "origin_text", "where_text", "state_text", "program_text", "clients", "count_in", "count_out", "unit", "waiting_on_host", "dropped_in", "not_taken_out", "traffic_text", "notes_text", "instruction_text", "hover_text", "toml_text", "via_text", "failed", "closable", "close_text", "port", "number", "link", "opened_at_us", "protocol", "listen_only", "hosting_device", "listen_address", "peer", "refused_in")
    BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    BUS_LABEL_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    BUS_KIND_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    OVERFLOW_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    WHERE_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROGRAM_TEXT_FIELD_NUMBER: _ClassVar[int]
    CLIENTS_FIELD_NUMBER: _ClassVar[int]
    COUNT_IN_FIELD_NUMBER: _ClassVar[int]
    COUNT_OUT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    WAITING_ON_HOST_FIELD_NUMBER: _ClassVar[int]
    DROPPED_IN_FIELD_NUMBER: _ClassVar[int]
    NOT_TAKEN_OUT_FIELD_NUMBER: _ClassVar[int]
    TRAFFIC_TEXT_FIELD_NUMBER: _ClassVar[int]
    NOTES_TEXT_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    VIA_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    CLOSABLE_FIELD_NUMBER: _ClassVar[int]
    CLOSE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PORT_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    LINK_FIELD_NUMBER: _ClassVar[int]
    OPENED_AT_US_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    LISTEN_ONLY_FIELD_NUMBER: _ClassVar[int]
    HOSTING_DEVICE_FIELD_NUMBER: _ClassVar[int]
    LISTEN_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PEER_FIELD_NUMBER: _ClassVar[int]
    REFUSED_IN_FIELD_NUMBER: _ClassVar[int]
    breakout_id: int
    bus_id: int
    bus_label: str
    uart_port: int
    bus_kind: str
    kind: BreakoutKind
    overflow: BreakoutOverflow
    origin: BreakoutOrigin
    origin_text: str
    where_text: str
    state_text: str
    program_text: str
    clients: int
    count_in: int
    count_out: int
    unit: str
    waiting_on_host: int
    dropped_in: int
    not_taken_out: int
    traffic_text: str
    notes_text: str
    instruction_text: str
    hover_text: str
    toml_text: str
    via_text: str
    failed: bool
    closable: bool
    close_text: str
    port: str
    number: int
    link: str
    opened_at_us: int
    protocol: BreakoutProtocol
    listen_only: bool
    hosting_device: str
    listen_address: str
    peer: str
    refused_in: int
    def __init__(self, breakout_id: _Optional[int] = ..., bus_id: _Optional[int] = ..., bus_label: _Optional[str] = ..., uart_port: _Optional[int] = ..., bus_kind: _Optional[str] = ..., kind: _Optional[_Union[BreakoutKind, str]] = ..., overflow: _Optional[_Union[BreakoutOverflow, str]] = ..., origin: _Optional[_Union[BreakoutOrigin, str]] = ..., origin_text: _Optional[str] = ..., where_text: _Optional[str] = ..., state_text: _Optional[str] = ..., program_text: _Optional[str] = ..., clients: _Optional[int] = ..., count_in: _Optional[int] = ..., count_out: _Optional[int] = ..., unit: _Optional[str] = ..., waiting_on_host: _Optional[int] = ..., dropped_in: _Optional[int] = ..., not_taken_out: _Optional[int] = ..., traffic_text: _Optional[str] = ..., notes_text: _Optional[str] = ..., instruction_text: _Optional[str] = ..., hover_text: _Optional[str] = ..., toml_text: _Optional[str] = ..., via_text: _Optional[str] = ..., failed: _Optional[bool] = ..., closable: _Optional[bool] = ..., close_text: _Optional[str] = ..., port: _Optional[str] = ..., number: _Optional[int] = ..., link: _Optional[str] = ..., opened_at_us: _Optional[int] = ..., protocol: _Optional[_Union[BreakoutProtocol, str]] = ..., listen_only: _Optional[bool] = ..., hosting_device: _Optional[str] = ..., listen_address: _Optional[str] = ..., peer: _Optional[str] = ..., refused_in: _Optional[int] = ...) -> None: ...

class BreakoutEvent(_message.Message):
    __slots__ = ("breakout_id", "kind", "bus_id", "uart_port", "data", "can_id", "extended", "remote", "count", "unit", "text", "client")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_UNSPECIFIED: _ClassVar[BreakoutEvent.Kind]
        INPUT: _ClassVar[BreakoutEvent.Kind]
        CONNECTED: _ClassVar[BreakoutEvent.Kind]
        DISCONNECTED: _ClassVar[BreakoutEvent.Kind]
        FAILED: _ClassVar[BreakoutEvent.Kind]
        OPENED: _ClassVar[BreakoutEvent.Kind]
        CLOSED: _ClassVar[BreakoutEvent.Kind]
        DROPPED_IN: _ClassVar[BreakoutEvent.Kind]
        NOT_TAKEN_OUT: _ClassVar[BreakoutEvent.Kind]
        LINE_SETTINGS: _ClassVar[BreakoutEvent.Kind]
    KIND_UNSPECIFIED: BreakoutEvent.Kind
    INPUT: BreakoutEvent.Kind
    CONNECTED: BreakoutEvent.Kind
    DISCONNECTED: BreakoutEvent.Kind
    FAILED: BreakoutEvent.Kind
    OPENED: BreakoutEvent.Kind
    CLOSED: BreakoutEvent.Kind
    DROPPED_IN: BreakoutEvent.Kind
    NOT_TAKEN_OUT: BreakoutEvent.Kind
    LINE_SETTINGS: BreakoutEvent.Kind
    BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    BUS_ID_FIELD_NUMBER: _ClassVar[int]
    UART_PORT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    CAN_ID_FIELD_NUMBER: _ClassVar[int]
    EXTENDED_FIELD_NUMBER: _ClassVar[int]
    REMOTE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CLIENT_FIELD_NUMBER: _ClassVar[int]
    breakout_id: int
    kind: BreakoutEvent.Kind
    bus_id: int
    uart_port: int
    data: bytes
    can_id: int
    extended: bool
    remote: bool
    count: int
    unit: int
    text: str
    client: int
    def __init__(self, breakout_id: _Optional[int] = ..., kind: _Optional[_Union[BreakoutEvent.Kind, str]] = ..., bus_id: _Optional[int] = ..., uart_port: _Optional[int] = ..., data: _Optional[bytes] = ..., can_id: _Optional[int] = ..., extended: _Optional[bool] = ..., remote: _Optional[bool] = ..., count: _Optional[int] = ..., unit: _Optional[int] = ..., text: _Optional[str] = ..., client: _Optional[int] = ...) -> None: ...

class CircuitChoice(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CircuitView(_message.Message):
    __slots__ = ("name", "source_text", "parts", "nets", "inputs", "outputs", "findings", "installable", "solver_text", "state_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    INSTALLABLE_FIELD_NUMBER: _ClassVar[int]
    SOLVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    source_text: str
    parts: _containers.RepeatedCompositeFieldContainer[CircuitPart]
    nets: _containers.RepeatedCompositeFieldContainer[CircuitNet]
    inputs: _containers.RepeatedScalarFieldContainer[str]
    outputs: _containers.RepeatedScalarFieldContainer[str]
    findings: _containers.RepeatedCompositeFieldContainer[SchematicFinding]
    installable: bool
    solver_text: str
    state_text: str
    def __init__(self, name: _Optional[str] = ..., source_text: _Optional[str] = ..., parts: _Optional[_Iterable[_Union[CircuitPart, _Mapping]]] = ..., nets: _Optional[_Iterable[_Union[CircuitNet, _Mapping]]] = ..., inputs: _Optional[_Iterable[str]] = ..., outputs: _Optional[_Iterable[str]] = ..., findings: _Optional[_Iterable[_Union[SchematicFinding, _Mapping]]] = ..., installable: _Optional[bool] = ..., solver_text: _Optional[str] = ..., state_text: _Optional[str] = ...) -> None: ...

class CircuitPart(_message.Message):
    __slots__ = ("reference", "category", "value_text", "parameter", "input", "text", "part_class")
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PARAMETER_FIELD_NUMBER: _ClassVar[int]
    INPUT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_CLASS_FIELD_NUMBER: _ClassVar[int]
    reference: str
    category: str
    value_text: str
    parameter: bool
    input: str
    text: str
    part_class: CircuitPartClass
    def __init__(self, reference: _Optional[str] = ..., category: _Optional[str] = ..., value_text: _Optional[str] = ..., parameter: _Optional[bool] = ..., input: _Optional[str] = ..., text: _Optional[str] = ..., part_class: _Optional[_Union[CircuitPartClass, str]] = ...) -> None: ...

class CircuitNet(_message.Message):
    __slots__ = ("name", "role", "hover_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    role: CircuitNetRole
    hover_text: str
    def __init__(self, name: _Optional[str] = ..., role: _Optional[_Union[CircuitNetRole, str]] = ..., hover_text: _Optional[str] = ...) -> None: ...

class CircuitSolveRequest(_message.Message):
    __slots__ = ("name", "inputs", "parameters")
    class InputsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...
    class ParametersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: float
        def __init__(self, key: _Optional[str] = ..., value: _Optional[float] = ...) -> None: ...
    NAME_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    PARAMETERS_FIELD_NUMBER: _ClassVar[int]
    name: str
    inputs: _containers.ScalarMap[str, float]
    parameters: _containers.ScalarMap[str, float]
    def __init__(self, name: _Optional[str] = ..., inputs: _Optional[_Mapping[str, float]] = ..., parameters: _Optional[_Mapping[str, float]] = ...) -> None: ...

class CircuitSolution(_message.Message):
    __slots__ = ("nets", "branches", "outputs", "sim_us")
    NETS_FIELD_NUMBER: _ClassVar[int]
    BRANCHES_FIELD_NUMBER: _ClassVar[int]
    OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    nets: _containers.RepeatedCompositeFieldContainer[NetValue]
    branches: _containers.RepeatedCompositeFieldContainer[BranchValue]
    outputs: _containers.RepeatedCompositeFieldContainer[NetValue]
    sim_us: int
    def __init__(self, nets: _Optional[_Iterable[_Union[NetValue, _Mapping]]] = ..., branches: _Optional[_Iterable[_Union[BranchValue, _Mapping]]] = ..., outputs: _Optional[_Iterable[_Union[NetValue, _Mapping]]] = ..., sim_us: _Optional[int] = ...) -> None: ...

class NetValue(_message.Message):
    __slots__ = ("name", "value", "unit", "value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    unit: str
    value_text: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[float] = ..., unit: _Optional[str] = ..., value_text: _Optional[str] = ...) -> None: ...

class BranchValue(_message.Message):
    __slots__ = ("name", "amps", "value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    AMPS_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    amps: float
    value_text: str
    def __init__(self, name: _Optional[str] = ..., amps: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class SwitchingView(_message.Message):
    __slots__ = ("networks", "empty_text", "sim_us")
    NETWORKS_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    networks: _containers.RepeatedCompositeFieldContainer[SwitchNetworkView]
    empty_text: str
    sim_us: int
    def __init__(self, networks: _Optional[_Iterable[_Union[SwitchNetworkView, _Mapping]]] = ..., empty_text: _Optional[str] = ..., sim_us: _Optional[int] = ...) -> None: ...

class SwitchNetworkView(_message.Message):
    __slots__ = ("name", "summary_text", "rows", "columns", "elements", "groups", "findings", "budget_text", "budget_ma", "budget_limit_ma", "not_mapped")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    BUDGET_TEXT_FIELD_NUMBER: _ClassVar[int]
    BUDGET_MA_FIELD_NUMBER: _ClassVar[int]
    BUDGET_LIMIT_MA_FIELD_NUMBER: _ClassVar[int]
    NOT_MAPPED_FIELD_NUMBER: _ClassVar[int]
    name: str
    summary_text: str
    rows: _containers.RepeatedScalarFieldContainer[str]
    columns: _containers.RepeatedScalarFieldContainer[str]
    elements: _containers.RepeatedCompositeFieldContainer[SwitchElementView]
    groups: _containers.RepeatedCompositeFieldContainer[NetGroup]
    findings: _containers.RepeatedCompositeFieldContainer[SwitchingFinding]
    budget_text: str
    budget_ma: float
    budget_limit_ma: float
    not_mapped: _containers.RepeatedCompositeFieldContainer[SwitchElementView]
    def __init__(self, name: _Optional[str] = ..., summary_text: _Optional[str] = ..., rows: _Optional[_Iterable[str]] = ..., columns: _Optional[_Iterable[str]] = ..., elements: _Optional[_Iterable[_Union[SwitchElementView, _Mapping]]] = ..., groups: _Optional[_Iterable[_Union[NetGroup, _Mapping]]] = ..., findings: _Optional[_Iterable[_Union[SwitchingFinding, _Mapping]]] = ..., budget_text: _Optional[str] = ..., budget_ma: _Optional[float] = ..., budget_limit_ma: _Optional[float] = ..., not_mapped: _Optional[_Iterable[_Union[SwitchElementView, _Mapping]]] = ...) -> None: ...

class SwitchElementView(_message.Message):
    __slots__ = ("reference", "kind_text", "commanded", "control_current", "contacts", "fault", "fault_text", "chain_text", "described_in_text", "timing_text", "operations", "control_ma", "control_ma_text", "fault_offers", "stages")
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    KIND_TEXT_FIELD_NUMBER: _ClassVar[int]
    COMMANDED_FIELD_NUMBER: _ClassVar[int]
    CONTROL_CURRENT_FIELD_NUMBER: _ClassVar[int]
    CONTACTS_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    CHAIN_TEXT_FIELD_NUMBER: _ClassVar[int]
    DESCRIBED_IN_TEXT_FIELD_NUMBER: _ClassVar[int]
    TIMING_TEXT_FIELD_NUMBER: _ClassVar[int]
    OPERATIONS_FIELD_NUMBER: _ClassVar[int]
    CONTROL_MA_FIELD_NUMBER: _ClassVar[int]
    CONTROL_MA_TEXT_FIELD_NUMBER: _ClassVar[int]
    FAULT_OFFERS_FIELD_NUMBER: _ClassVar[int]
    STAGES_FIELD_NUMBER: _ClassVar[int]
    reference: str
    kind_text: str
    commanded: bool
    control_current: bool
    contacts: _containers.RepeatedCompositeFieldContainer[ContactView]
    fault: SwitchingFaultKind
    fault_text: str
    chain_text: str
    described_in_text: str
    timing_text: str
    operations: int
    control_ma: float
    control_ma_text: str
    fault_offers: _containers.RepeatedCompositeFieldContainer[SwitchingFaultOffer]
    stages: _containers.RepeatedCompositeFieldContainer[SwitchStageChoice]
    def __init__(self, reference: _Optional[str] = ..., kind_text: _Optional[str] = ..., commanded: _Optional[bool] = ..., control_current: _Optional[bool] = ..., contacts: _Optional[_Iterable[_Union[ContactView, _Mapping]]] = ..., fault: _Optional[_Union[SwitchingFaultKind, str]] = ..., fault_text: _Optional[str] = ..., chain_text: _Optional[str] = ..., described_in_text: _Optional[str] = ..., timing_text: _Optional[str] = ..., operations: _Optional[int] = ..., control_ma: _Optional[float] = ..., control_ma_text: _Optional[str] = ..., fault_offers: _Optional[_Iterable[_Union[SwitchingFaultOffer, _Mapping]]] = ..., stages: _Optional[_Iterable[_Union[SwitchStageChoice, _Mapping]]] = ...) -> None: ...

class SwitchingFaultOffer(_message.Message):
    __slots__ = ("kind", "text")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    kind: SwitchingFaultKind
    text: str
    def __init__(self, kind: _Optional[_Union[SwitchingFaultKind, str]] = ..., text: _Optional[str] = ...) -> None: ...

class SwitchStageChoice(_message.Message):
    __slots__ = ("stage", "text", "fault_text")
    STAGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FAULT_TEXT_FIELD_NUMBER: _ClassVar[int]
    stage: str
    text: str
    fault_text: str
    def __init__(self, stage: _Optional[str] = ..., text: _Optional[str] = ..., fault_text: _Optional[str] = ...) -> None: ...

class ContactView(_message.Message):
    __slots__ = ("contact", "form", "nets", "state", "since_us", "state_text")
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    FORM_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    SINCE_US_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    contact: int
    form: ContactForm
    nets: _containers.RepeatedScalarFieldContainer[str]
    state: ContactState
    since_us: int
    state_text: str
    def __init__(self, contact: _Optional[int] = ..., form: _Optional[_Union[ContactForm, str]] = ..., nets: _Optional[_Iterable[str]] = ..., state: _Optional[_Union[ContactState, str]] = ..., since_us: _Optional[int] = ..., state_text: _Optional[str] = ...) -> None: ...

class NetGroup(_message.Message):
    __slots__ = ("group_id", "nets", "driver_text", "shorted")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    DRIVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHORTED_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    nets: _containers.RepeatedScalarFieldContainer[str]
    driver_text: str
    shorted: bool
    def __init__(self, group_id: _Optional[int] = ..., nets: _Optional[_Iterable[str]] = ..., driver_text: _Optional[str] = ..., shorted: _Optional[bool] = ...) -> None: ...

class SwitchingFinding(_message.Message):
    __slots__ = ("kind", "text", "at_us", "rule", "elements", "definition_place")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    RULE_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_PLACE_FIELD_NUMBER: _ClassVar[int]
    kind: SwitchingFindingKind
    text: str
    at_us: int
    rule: str
    elements: _containers.RepeatedScalarFieldContainer[str]
    definition_place: CodePlace
    def __init__(self, kind: _Optional[_Union[SwitchingFindingKind, str]] = ..., text: _Optional[str] = ..., at_us: _Optional[int] = ..., rule: _Optional[str] = ..., elements: _Optional[_Iterable[str]] = ..., definition_place: _Optional[_Union[CodePlace, _Mapping]] = ...) -> None: ...

class SwitchingFault(_message.Message):
    __slots__ = ("network", "element", "contact", "stage", "kind", "set", "at_us", "until_restart")
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    STAGE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SET_FIELD_NUMBER: _ClassVar[int]
    AT_US_FIELD_NUMBER: _ClassVar[int]
    UNTIL_RESTART_FIELD_NUMBER: _ClassVar[int]
    network: str
    element: str
    contact: int
    stage: str
    kind: SwitchingFaultKind
    set: bool
    at_us: int
    until_restart: bool
    def __init__(self, network: _Optional[str] = ..., element: _Optional[str] = ..., contact: _Optional[int] = ..., stage: _Optional[str] = ..., kind: _Optional[_Union[SwitchingFaultKind, str]] = ..., set: _Optional[bool] = ..., at_us: _Optional[int] = ..., until_restart: _Optional[bool] = ...) -> None: ...

class SwitchingPathRequest(_message.Message):
    __slots__ = ("network", "from_net", "to_net")
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    FROM_NET_FIELD_NUMBER: _ClassVar[int]
    TO_NET_FIELD_NUMBER: _ClassVar[int]
    network: str
    from_net: str
    to_net: str
    def __init__(self, network: _Optional[str] = ..., from_net: _Optional[str] = ..., to_net: _Optional[str] = ...) -> None: ...

class SwitchingCheck(_message.Message):
    __slots__ = ("kind", "from_net", "to_net", "nets", "within_us", "min_gap_us")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FROM_NET_FIELD_NUMBER: _ClassVar[int]
    TO_NET_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    WITHIN_US_FIELD_NUMBER: _ClassVar[int]
    MIN_GAP_US_FIELD_NUMBER: _ClassVar[int]
    kind: SwitchingCheckKind
    from_net: str
    to_net: str
    nets: str
    within_us: int
    min_gap_us: int
    def __init__(self, kind: _Optional[_Union[SwitchingCheckKind, str]] = ..., from_net: _Optional[str] = ..., to_net: _Optional[str] = ..., nets: _Optional[str] = ..., within_us: _Optional[int] = ..., min_gap_us: _Optional[int] = ...) -> None: ...

class SwitchingCheckRequest(_message.Message):
    __slots__ = ("network", "element", "contact", "checks", "faults", "window_us")
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    FAULTS_FIELD_NUMBER: _ClassVar[int]
    WINDOW_US_FIELD_NUMBER: _ClassVar[int]
    network: str
    element: str
    contact: int
    checks: _containers.RepeatedCompositeFieldContainer[SwitchingCheck]
    faults: _containers.RepeatedCompositeFieldContainer[SwitchingFault]
    window_us: int
    def __init__(self, network: _Optional[str] = ..., element: _Optional[str] = ..., contact: _Optional[int] = ..., checks: _Optional[_Iterable[_Union[SwitchingCheck, _Mapping]]] = ..., faults: _Optional[_Iterable[_Union[SwitchingFault, _Mapping]]] = ..., window_us: _Optional[int] = ...) -> None: ...

class SwitchingLanesRequest(_message.Message):
    __slots__ = ("network", "elements", "from_us", "to_us")
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    network: str
    elements: _containers.RepeatedScalarFieldContainer[str]
    from_us: int
    to_us: int
    def __init__(self, network: _Optional[str] = ..., elements: _Optional[_Iterable[str]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ...) -> None: ...

class SwitchingLanes(_message.Message):
    __slots__ = ("elements", "sim_us", "empty_text")
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    elements: _containers.RepeatedCompositeFieldContainer[SwitchElementLanes]
    sim_us: int
    empty_text: str
    def __init__(self, elements: _Optional[_Iterable[_Union[SwitchElementLanes, _Mapping]]] = ..., sim_us: _Optional[int] = ..., empty_text: _Optional[str] = ...) -> None: ...

class SwitchElementLanes(_message.Message):
    __slots__ = ("network", "element", "control_title", "contact_title", "control_at_start", "contact_at_start", "known_at_start", "control", "contact", "hover_text")
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    CONTROL_TITLE_FIELD_NUMBER: _ClassVar[int]
    CONTACT_TITLE_FIELD_NUMBER: _ClassVar[int]
    CONTROL_AT_START_FIELD_NUMBER: _ClassVar[int]
    CONTACT_AT_START_FIELD_NUMBER: _ClassVar[int]
    KNOWN_AT_START_FIELD_NUMBER: _ClassVar[int]
    CONTROL_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    HOVER_TEXT_FIELD_NUMBER: _ClassVar[int]
    network: str
    element: str
    control_title: str
    contact_title: str
    control_at_start: bool
    contact_at_start: ContactState
    known_at_start: bool
    control: _containers.RepeatedCompositeFieldContainer[SwitchLaneChange]
    contact: _containers.RepeatedCompositeFieldContainer[SwitchLaneChange]
    hover_text: str
    def __init__(self, network: _Optional[str] = ..., element: _Optional[str] = ..., control_title: _Optional[str] = ..., contact_title: _Optional[str] = ..., control_at_start: _Optional[bool] = ..., contact_at_start: _Optional[_Union[ContactState, str]] = ..., known_at_start: _Optional[bool] = ..., control: _Optional[_Iterable[_Union[SwitchLaneChange, _Mapping]]] = ..., contact: _Optional[_Iterable[_Union[SwitchLaneChange, _Mapping]]] = ..., hover_text: _Optional[str] = ...) -> None: ...

class SwitchLaneChange(_message.Message):
    __slots__ = ("sim_us", "on", "state", "bounce", "text")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    ON_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    BOUNCE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    on: bool
    state: ContactState
    bounce: bool
    text: str
    def __init__(self, sim_us: _Optional[int] = ..., on: _Optional[bool] = ..., state: _Optional[_Union[ContactState, str]] = ..., bounce: _Optional[bool] = ..., text: _Optional[str] = ...) -> None: ...

class SwitchingPathView(_message.Message):
    __slots__ = ("connected", "text", "through")
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    THROUGH_FIELD_NUMBER: _ClassVar[int]
    connected: bool
    text: str
    through: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, connected: _Optional[bool] = ..., text: _Optional[str] = ..., through: _Optional[_Iterable[str]] = ...) -> None: ...

class SwitchingEvent(_message.Message):
    __slots__ = ("network", "kind", "element", "contact", "commanded", "contact_state", "bounce", "group", "rule", "budget_ma", "budget_limit_ma", "fault", "fault_set", "paused", "text")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_UNSPECIFIED: _ClassVar[SwitchingEvent.Kind]
        COMMAND: _ClassVar[SwitchingEvent.Kind]
        CONTACT: _ClassVar[SwitchingEvent.Kind]
        GROUP: _ClassVar[SwitchingEvent.Kind]
        RULE: _ClassVar[SwitchingEvent.Kind]
        TIMING: _ClassVar[SwitchingEvent.Kind]
        SHORT: _ClassVar[SwitchingEvent.Kind]
        BUDGET: _ClassVar[SwitchingEvent.Kind]
        FAULT: _ClassVar[SwitchingEvent.Kind]
    KIND_UNSPECIFIED: SwitchingEvent.Kind
    COMMAND: SwitchingEvent.Kind
    CONTACT: SwitchingEvent.Kind
    GROUP: SwitchingEvent.Kind
    RULE: SwitchingEvent.Kind
    TIMING: SwitchingEvent.Kind
    SHORT: SwitchingEvent.Kind
    BUDGET: SwitchingEvent.Kind
    FAULT: SwitchingEvent.Kind
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    COMMANDED_FIELD_NUMBER: _ClassVar[int]
    CONTACT_STATE_FIELD_NUMBER: _ClassVar[int]
    BOUNCE_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    RULE_FIELD_NUMBER: _ClassVar[int]
    BUDGET_MA_FIELD_NUMBER: _ClassVar[int]
    BUDGET_LIMIT_MA_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    FAULT_SET_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    network: str
    kind: SwitchingEvent.Kind
    element: str
    contact: int
    commanded: bool
    contact_state: ContactState
    bounce: bool
    group: NetGroup
    rule: str
    budget_ma: float
    budget_limit_ma: float
    fault: SwitchingFaultKind
    fault_set: bool
    paused: bool
    text: str
    def __init__(self, network: _Optional[str] = ..., kind: _Optional[_Union[SwitchingEvent.Kind, str]] = ..., element: _Optional[str] = ..., contact: _Optional[int] = ..., commanded: _Optional[bool] = ..., contact_state: _Optional[_Union[ContactState, str]] = ..., bounce: _Optional[bool] = ..., group: _Optional[_Union[NetGroup, _Mapping]] = ..., rule: _Optional[str] = ..., budget_ma: _Optional[float] = ..., budget_limit_ma: _Optional[float] = ..., fault: _Optional[_Union[SwitchingFaultKind, str]] = ..., fault_set: _Optional[bool] = ..., paused: _Optional[bool] = ..., text: _Optional[str] = ...) -> None: ...

class ScenarioList(_message.Message):
    __slots__ = ("scenarios", "empty_text")
    SCENARIOS_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    scenarios: _containers.RepeatedCompositeFieldContainer[ScenarioEntry]
    empty_text: str
    def __init__(self, scenarios: _Optional[_Iterable[_Union[ScenarioEntry, _Mapping]]] = ..., empty_text: _Optional[str] = ...) -> None: ...

class ScenarioEntry(_message.Message):
    __slots__ = ("file", "name", "description", "findings", "runnable")
    FILE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    RUNNABLE_FIELD_NUMBER: _ClassVar[int]
    file: str
    name: str
    description: str
    findings: _containers.RepeatedCompositeFieldContainer[ScenarioFinding]
    runnable: bool
    def __init__(self, file: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., findings: _Optional[_Iterable[_Union[ScenarioFinding, _Mapping]]] = ..., runnable: _Optional[bool] = ...) -> None: ...

class ScenarioFinding(_message.Message):
    __slots__ = ("line", "text")
    LINE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    line: int
    text: str
    def __init__(self, line: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class ScenarioRunRequest(_message.Message):
    __slots__ = ("file", "toml_text", "write_report")
    FILE_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    WRITE_REPORT_FIELD_NUMBER: _ClassVar[int]
    file: str
    toml_text: str
    write_report: bool
    def __init__(self, file: _Optional[str] = ..., toml_text: _Optional[str] = ..., write_report: _Optional[bool] = ...) -> None: ...

class ScenarioRunStarted(_message.Message):
    __slots__ = ("run_id", "ack")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ACK_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    ack: Ack
    def __init__(self, run_id: _Optional[int] = ..., ack: _Optional[_Union[Ack, _Mapping]] = ...) -> None: ...

class ScenarioRunChoice(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    def __init__(self, run_id: _Optional[int] = ...) -> None: ...

class ScenarioRunList(_message.Message):
    __slots__ = ("runs",)
    RUNS_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[ScenarioRunView]
    def __init__(self, runs: _Optional[_Iterable[_Union[ScenarioRunView, _Mapping]]] = ...) -> None: ...

class ScenarioRunView(_message.Message):
    __slots__ = ("run_id", "name", "state_text", "done", "verdict", "points", "outcomes", "report_files", "file", "ended_at_s", "failure")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    OUTCOMES_FIELD_NUMBER: _ClassVar[int]
    REPORT_FILES_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_S_FIELD_NUMBER: _ClassVar[int]
    FAILURE_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    name: str
    state_text: str
    done: bool
    verdict: RunVerdict
    points: _containers.RepeatedCompositeFieldContainer[SweepPoint]
    outcomes: _containers.RepeatedCompositeFieldContainer[ExpectationOutcome]
    report_files: _containers.RepeatedScalarFieldContainer[str]
    file: str
    ended_at_s: int
    failure: ScenarioFailure
    def __init__(self, run_id: _Optional[int] = ..., name: _Optional[str] = ..., state_text: _Optional[str] = ..., done: _Optional[bool] = ..., verdict: _Optional[_Union[RunVerdict, str]] = ..., points: _Optional[_Iterable[_Union[SweepPoint, _Mapping]]] = ..., outcomes: _Optional[_Iterable[_Union[ExpectationOutcome, _Mapping]]] = ..., report_files: _Optional[_Iterable[str]] = ..., file: _Optional[str] = ..., ended_at_s: _Optional[int] = ..., failure: _Optional[_Union[ScenarioFailure, _Mapping]] = ...) -> None: ...

class ScenarioFailure(_message.Message):
    __slots__ = ("reason_text", "place", "fails_at_us", "frames")
    REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    FAILS_AT_US_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    reason_text: str
    place: CodePlace
    fails_at_us: int
    frames: _containers.RepeatedCompositeFieldContainer[DebugFrame]
    def __init__(self, reason_text: _Optional[str] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ..., fails_at_us: _Optional[int] = ..., frames: _Optional[_Iterable[_Union[DebugFrame, _Mapping]]] = ...) -> None: ...

class SweepPoint(_message.Message):
    __slots__ = ("index", "at", "measures")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    MEASURES_FIELD_NUMBER: _ClassVar[int]
    index: int
    at: _containers.RepeatedCompositeFieldContainer[SweepCoordinate]
    measures: _containers.RepeatedCompositeFieldContainer[MeasuredValue]
    def __init__(self, index: _Optional[int] = ..., at: _Optional[_Iterable[_Union[SweepCoordinate, _Mapping]]] = ..., measures: _Optional[_Iterable[_Union[MeasuredValue, _Mapping]]] = ...) -> None: ...

class SweepCoordinate(_message.Message):
    __slots__ = ("target", "value", "value_text")
    TARGET_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    target: str
    value: float
    value_text: str
    def __init__(self, target: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class MeasuredValue(_message.Message):
    __slots__ = ("name", "value", "value_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: float
    value_text: str
    def __init__(self, name: _Optional[str] = ..., value: _Optional[float] = ..., value_text: _Optional[str] = ...) -> None: ...

class ExpectationOutcome(_message.Message):
    __slots__ = ("text", "met", "value_text", "line", "limit_text")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MET_FIELD_NUMBER: _ClassVar[int]
    VALUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    met: bool
    value_text: str
    line: int
    limit_text: str
    def __init__(self, text: _Optional[str] = ..., met: _Optional[bool] = ..., value_text: _Optional[str] = ..., line: _Optional[int] = ..., limit_text: _Optional[str] = ...) -> None: ...

class ReportRequest(_message.Message):
    __slots__ = ("run_id", "format")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    format: ReportFormat
    def __init__(self, run_id: _Optional[int] = ..., format: _Optional[_Union[ReportFormat, str]] = ...) -> None: ...

class ReportDocument(_message.Message):
    __slots__ = ("content", "media_type", "file_name")
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    MEDIA_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    content: bytes
    media_type: str
    file_name: str
    def __init__(self, content: _Optional[bytes] = ..., media_type: _Optional[str] = ..., file_name: _Optional[str] = ...) -> None: ...

class ScenarioTextRequest(_message.Message):
    __slots__ = ("toml_text", "kind")
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    toml_text: str
    kind: ScenarioTextKind
    def __init__(self, toml_text: _Optional[str] = ..., kind: _Optional[_Union[ScenarioTextKind, str]] = ...) -> None: ...

class ScenarioText(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class RegisterAccess(_message.Message):
    __slots__ = ("address", "value", "write", "layout", "register_id", "text")
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    WRITE_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    REGISTER_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    address: int
    value: int
    write: bool
    layout: int
    register_id: int
    text: str
    def __init__(self, address: _Optional[int] = ..., value: _Optional[int] = ..., write: _Optional[bool] = ..., layout: _Optional[int] = ..., register_id: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class RegisterHistoryRequest(_message.Message):
    __slots__ = ("register_ids", "from_us", "to_us", "writes_only", "most")
    REGISTER_IDS_FIELD_NUMBER: _ClassVar[int]
    FROM_US_FIELD_NUMBER: _ClassVar[int]
    TO_US_FIELD_NUMBER: _ClassVar[int]
    WRITES_ONLY_FIELD_NUMBER: _ClassVar[int]
    MOST_FIELD_NUMBER: _ClassVar[int]
    register_ids: _containers.RepeatedScalarFieldContainer[int]
    from_us: int
    to_us: int
    writes_only: bool
    most: int
    def __init__(self, register_ids: _Optional[_Iterable[int]] = ..., from_us: _Optional[int] = ..., to_us: _Optional[int] = ..., writes_only: _Optional[bool] = ..., most: _Optional[int] = ...) -> None: ...

class RegisterHistory(_message.Message):
    __slots__ = ("accesses", "total", "summary_text", "empty_text")
    ACCESSES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_TEXT_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    accesses: _containers.RepeatedCompositeFieldContainer[RegisterAccessAt]
    total: int
    summary_text: str
    empty_text: str
    def __init__(self, accesses: _Optional[_Iterable[_Union[RegisterAccessAt, _Mapping]]] = ..., total: _Optional[int] = ..., summary_text: _Optional[str] = ..., empty_text: _Optional[str] = ...) -> None: ...

class RegisterAccessAt(_message.Message):
    __slots__ = ("sim_us", "register_id", "value", "write", "call_site", "event_seq", "text", "poked", "change_text", "transfer_text", "caused")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    REGISTER_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    WRITE_FIELD_NUMBER: _ClassVar[int]
    CALL_SITE_FIELD_NUMBER: _ClassVar[int]
    EVENT_SEQ_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    POKED_FIELD_NUMBER: _ClassVar[int]
    CHANGE_TEXT_FIELD_NUMBER: _ClassVar[int]
    TRANSFER_TEXT_FIELD_NUMBER: _ClassVar[int]
    CAUSED_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    register_id: int
    value: int
    write: bool
    call_site: int
    event_seq: int
    text: str
    poked: bool
    change_text: str
    transfer_text: str
    caused: _containers.RepeatedCompositeFieldContainer[CausedStep]
    def __init__(self, sim_us: _Optional[int] = ..., register_id: _Optional[int] = ..., value: _Optional[int] = ..., write: _Optional[bool] = ..., call_site: _Optional[int] = ..., event_seq: _Optional[int] = ..., text: _Optional[str] = ..., poked: _Optional[bool] = ..., change_text: _Optional[str] = ..., transfer_text: _Optional[str] = ..., caused: _Optional[_Iterable[_Union[CausedStep, _Mapping]]] = ...) -> None: ...

class CausedStep(_message.Message):
    __slots__ = ("sim_us", "text", "pin_id", "network", "element")
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PIN_ID_FIELD_NUMBER: _ClassVar[int]
    NETWORK_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    sim_us: int
    text: str
    pin_id: int
    network: str
    element: str
    def __init__(self, sim_us: _Optional[int] = ..., text: _Optional[str] = ..., pin_id: _Optional[int] = ..., network: _Optional[str] = ..., element: _Optional[str] = ...) -> None: ...

class DeviceRegisterWrite(_message.Message):
    __slots__ = ("register_id", "value", "undo")
    REGISTER_ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNDO_FIELD_NUMBER: _ClassVar[int]
    register_id: int
    value: int
    undo: bool
    def __init__(self, register_id: _Optional[int] = ..., value: _Optional[int] = ..., undo: _Optional[bool] = ...) -> None: ...

class DisplayList(_message.Message):
    __slots__ = ("displays", "empty_text")
    DISPLAYS_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    displays: _containers.RepeatedCompositeFieldContainer[DisplayEntry]
    empty_text: str
    def __init__(self, displays: _Optional[_Iterable[_Union[DisplayEntry, _Mapping]]] = ..., empty_text: _Optional[str] = ...) -> None: ...

class DisplayEntry(_message.Message):
    __slots__ = ("name", "model", "width", "height", "depth", "target_text", "unavailable_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    TARGET_TEXT_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    model: str
    width: int
    height: int
    depth: int
    target_text: str
    unavailable_text: str
    def __init__(self, name: _Optional[str] = ..., model: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., depth: _Optional[int] = ..., target_text: _Optional[str] = ..., unavailable_text: _Optional[str] = ...) -> None: ...

class DisplayChoice(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class DisplayWatch(_message.Message):
    __slots__ = ("name", "max_frames_per_second")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MAX_FRAMES_PER_SECOND_FIELD_NUMBER: _ClassVar[int]
    name: str
    max_frames_per_second: int
    def __init__(self, name: _Optional[str] = ..., max_frames_per_second: _Optional[int] = ...) -> None: ...

class DisplayFrame(_message.Message):
    __slots__ = ("name", "sim_us", "width", "height", "depth", "pixels", "display_on", "contrast", "inverted", "entire_on", "frames_written", "rows_per_byte", "rate_text")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    PIXELS_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_ON_FIELD_NUMBER: _ClassVar[int]
    CONTRAST_FIELD_NUMBER: _ClassVar[int]
    INVERTED_FIELD_NUMBER: _ClassVar[int]
    ENTIRE_ON_FIELD_NUMBER: _ClassVar[int]
    FRAMES_WRITTEN_FIELD_NUMBER: _ClassVar[int]
    ROWS_PER_BYTE_FIELD_NUMBER: _ClassVar[int]
    RATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    name: str
    sim_us: int
    width: int
    height: int
    depth: int
    pixels: bytes
    display_on: bool
    contrast: int
    inverted: bool
    entire_on: bool
    frames_written: int
    rows_per_byte: int
    rate_text: str
    def __init__(self, name: _Optional[str] = ..., sim_us: _Optional[int] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., depth: _Optional[int] = ..., pixels: _Optional[bytes] = ..., display_on: _Optional[bool] = ..., contrast: _Optional[int] = ..., inverted: _Optional[bool] = ..., entire_on: _Optional[bool] = ..., frames_written: _Optional[int] = ..., rows_per_byte: _Optional[int] = ..., rate_text: _Optional[str] = ...) -> None: ...

class SchematicDrawing(_message.Message):
    __slots__ = ("revision", "title_text", "sheets", "nets", "notes", "empty_text", "toml_text")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    SHEETS_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    EMPTY_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    title_text: str
    sheets: _containers.RepeatedCompositeFieldContainer[SchematicSheet]
    nets: _containers.RepeatedCompositeFieldContainer[SchematicNet]
    notes: _containers.RepeatedScalarFieldContainer[str]
    empty_text: str
    toml_text: str
    def __init__(self, revision: _Optional[int] = ..., title_text: _Optional[str] = ..., sheets: _Optional[_Iterable[_Union[SchematicSheet, _Mapping]]] = ..., nets: _Optional[_Iterable[_Union[SchematicNet, _Mapping]]] = ..., notes: _Optional[_Iterable[str]] = ..., empty_text: _Optional[str] = ..., toml_text: _Optional[str] = ...) -> None: ...

class SchematicSheet(_message.Message):
    __slots__ = ("key", "name", "parent_key", "width", "height", "figures", "texts", "wires", "parts", "boxes")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PARENT_KEY_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FIGURES_FIELD_NUMBER: _ClassVar[int]
    TEXTS_FIELD_NUMBER: _ClassVar[int]
    WIRES_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    BOXES_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    parent_key: str
    width: int
    height: int
    figures: _containers.RepeatedCompositeFieldContainer[SchematicFigure]
    texts: _containers.RepeatedCompositeFieldContainer[SchematicText]
    wires: _containers.RepeatedCompositeFieldContainer[SchematicWire]
    parts: _containers.RepeatedCompositeFieldContainer[SchematicPart]
    boxes: _containers.RepeatedCompositeFieldContainer[SchematicSheetBox]
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., parent_key: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., figures: _Optional[_Iterable[_Union[SchematicFigure, _Mapping]]] = ..., texts: _Optional[_Iterable[_Union[SchematicText, _Mapping]]] = ..., wires: _Optional[_Iterable[_Union[SchematicWire, _Mapping]]] = ..., parts: _Optional[_Iterable[_Union[SchematicPart, _Mapping]]] = ..., boxes: _Optional[_Iterable[_Union[SchematicSheetBox, _Mapping]]] = ...) -> None: ...

class SchematicFigure(_message.Message):
    __slots__ = ("shape", "xy", "radius", "width", "fill", "role", "dashed", "dimmed", "net_id")
    class Shape(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        LINE: _ClassVar[SchematicFigure.Shape]
        POLYGON: _ClassVar[SchematicFigure.Shape]
        CIRCLE: _ClassVar[SchematicFigure.Shape]
        ARC: _ClassVar[SchematicFigure.Shape]
        TRIANGLES: _ClassVar[SchematicFigure.Shape]
    LINE: SchematicFigure.Shape
    POLYGON: SchematicFigure.Shape
    CIRCLE: SchematicFigure.Shape
    ARC: SchematicFigure.Shape
    TRIANGLES: SchematicFigure.Shape
    class Fill(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        NONE: _ClassVar[SchematicFigure.Fill]
        BODY: _ClassVar[SchematicFigure.Fill]
        SOLID: _ClassVar[SchematicFigure.Fill]
    NONE: SchematicFigure.Fill
    BODY: SchematicFigure.Fill
    SOLID: SchematicFigure.Fill
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    XY_FIELD_NUMBER: _ClassVar[int]
    RADIUS_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    FILL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    DASHED_FIELD_NUMBER: _ClassVar[int]
    DIMMED_FIELD_NUMBER: _ClassVar[int]
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    shape: SchematicFigure.Shape
    xy: _containers.RepeatedScalarFieldContainer[int]
    radius: int
    width: int
    fill: SchematicFigure.Fill
    role: SchematicRole
    dashed: bool
    dimmed: bool
    net_id: int
    def __init__(self, shape: _Optional[_Union[SchematicFigure.Shape, str]] = ..., xy: _Optional[_Iterable[int]] = ..., radius: _Optional[int] = ..., width: _Optional[int] = ..., fill: _Optional[_Union[SchematicFigure.Fill, str]] = ..., role: _Optional[_Union[SchematicRole, str]] = ..., dashed: _Optional[bool] = ..., dimmed: _Optional[bool] = ..., net_id: _Optional[int] = ...) -> None: ...

class SchematicText(_message.Message):
    __slots__ = ("x", "y", "size", "width", "vertical", "across", "upright", "role", "text", "bars", "dimmed", "net_id")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    ACROSS_FIELD_NUMBER: _ClassVar[int]
    UPRIGHT_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    BARS_FIELD_NUMBER: _ClassVar[int]
    DIMMED_FIELD_NUMBER: _ClassVar[int]
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    x: int
    y: int
    size: int
    width: int
    vertical: bool
    across: SchematicAnchor
    upright: SchematicAnchor
    role: SchematicRole
    text: str
    bars: _containers.RepeatedCompositeFieldContainer[SchematicBar]
    dimmed: bool
    net_id: int
    def __init__(self, x: _Optional[int] = ..., y: _Optional[int] = ..., size: _Optional[int] = ..., width: _Optional[int] = ..., vertical: _Optional[bool] = ..., across: _Optional[_Union[SchematicAnchor, str]] = ..., upright: _Optional[_Union[SchematicAnchor, str]] = ..., role: _Optional[_Union[SchematicRole, str]] = ..., text: _Optional[str] = ..., bars: _Optional[_Iterable[_Union[SchematicBar, _Mapping]]] = ..., dimmed: _Optional[bool] = ..., net_id: _Optional[int] = ...) -> None: ...

class SchematicBar(_message.Message):
    __slots__ = ("first", "end")
    FIRST_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    first: int
    end: int
    def __init__(self, first: _Optional[int] = ..., end: _Optional[int] = ...) -> None: ...

class SchematicWire(_message.Message):
    __slots__ = ("net_id", "x1", "y1", "x2", "y2", "bus")
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    X1_FIELD_NUMBER: _ClassVar[int]
    Y1_FIELD_NUMBER: _ClassVar[int]
    X2_FIELD_NUMBER: _ClassVar[int]
    Y2_FIELD_NUMBER: _ClassVar[int]
    BUS_FIELD_NUMBER: _ClassVar[int]
    net_id: int
    x1: int
    y1: int
    x2: int
    y2: int
    bus: bool
    def __init__(self, net_id: _Optional[int] = ..., x1: _Optional[int] = ..., y1: _Optional[int] = ..., x2: _Optional[int] = ..., y2: _Optional[int] = ..., bus: _Optional[bool] = ...) -> None: ...

class SchematicPart(_message.Message):
    __slots__ = ("reference", "text", "left", "top", "right", "bottom", "board_key", "pins")
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    LEFT_FIELD_NUMBER: _ClassVar[int]
    TOP_FIELD_NUMBER: _ClassVar[int]
    RIGHT_FIELD_NUMBER: _ClassVar[int]
    BOTTOM_FIELD_NUMBER: _ClassVar[int]
    BOARD_KEY_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    reference: str
    text: str
    left: int
    top: int
    right: int
    bottom: int
    board_key: str
    pins: _containers.RepeatedCompositeFieldContainer[SchematicPin]
    def __init__(self, reference: _Optional[str] = ..., text: _Optional[str] = ..., left: _Optional[int] = ..., top: _Optional[int] = ..., right: _Optional[int] = ..., bottom: _Optional[int] = ..., board_key: _Optional[str] = ..., pins: _Optional[_Iterable[_Union[SchematicPin, _Mapping]]] = ...) -> None: ...

class SchematicPin(_message.Message):
    __slots__ = ("number", "name", "x", "y", "net_id")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    number: str
    name: str
    x: int
    y: int
    net_id: int
    def __init__(self, number: _Optional[str] = ..., name: _Optional[str] = ..., x: _Optional[int] = ..., y: _Optional[int] = ..., net_id: _Optional[int] = ...) -> None: ...

class SchematicNet(_message.Message):
    __slots__ = ("net_id", "name", "full_name", "pin_texts", "kind", "board_key", "known_text", "told_at", "entry_text")
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FULL_NAME_FIELD_NUMBER: _ClassVar[int]
    PIN_TEXTS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    BOARD_KEY_FIELD_NUMBER: _ClassVar[int]
    KNOWN_TEXT_FIELD_NUMBER: _ClassVar[int]
    TOLD_AT_FIELD_NUMBER: _ClassVar[int]
    ENTRY_TEXT_FIELD_NUMBER: _ClassVar[int]
    net_id: int
    name: str
    full_name: str
    pin_texts: _containers.RepeatedScalarFieldContainer[str]
    kind: SchematicNetKind
    board_key: str
    known_text: str
    told_at: str
    entry_text: str
    def __init__(self, net_id: _Optional[int] = ..., name: _Optional[str] = ..., full_name: _Optional[str] = ..., pin_texts: _Optional[_Iterable[str]] = ..., kind: _Optional[_Union[SchematicNetKind, str]] = ..., board_key: _Optional[str] = ..., known_text: _Optional[str] = ..., told_at: _Optional[str] = ..., entry_text: _Optional[str] = ...) -> None: ...

class SchematicState(_message.Message):
    __slots__ = ("board_revision", "revision", "sim_us", "nets", "held_text")
    BOARD_REVISION_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    SIM_US_FIELD_NUMBER: _ClassVar[int]
    NETS_FIELD_NUMBER: _ClassVar[int]
    HELD_TEXT_FIELD_NUMBER: _ClassVar[int]
    board_revision: int
    revision: int
    sim_us: int
    nets: _containers.RepeatedCompositeFieldContainer[SchematicNetState]
    held_text: str
    def __init__(self, board_revision: _Optional[int] = ..., revision: _Optional[int] = ..., sim_us: _Optional[int] = ..., nets: _Optional[_Iterable[_Union[SchematicNetState, _Mapping]]] = ..., held_text: _Optional[str] = ...) -> None: ...

class SchematicNetState(_message.Message):
    __slots__ = ("net_id", "level", "state_text", "detail_text", "active", "fault")
    NET_ID_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    DETAIL_TEXT_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    FAULT_FIELD_NUMBER: _ClassVar[int]
    net_id: int
    level: SchematicNetLevel
    state_text: str
    detail_text: str
    active: bool
    fault: bool
    def __init__(self, net_id: _Optional[int] = ..., level: _Optional[_Union[SchematicNetLevel, str]] = ..., state_text: _Optional[str] = ..., detail_text: _Optional[str] = ..., active: _Optional[bool] = ..., fault: _Optional[bool] = ...) -> None: ...

class SchematicSheetBox(_message.Message):
    __slots__ = ("x", "y", "width", "height", "sheet_key")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SHEET_KEY_FIELD_NUMBER: _ClassVar[int]
    x: int
    y: int
    width: int
    height: int
    sheet_key: str
    def __init__(self, x: _Optional[int] = ..., y: _Optional[int] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., sheet_key: _Optional[str] = ...) -> None: ...

class FuzzingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FuzzingPlan(_message.Message):
    __slots__ = ("sources", "build_text", "build_note", "unavailable")
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    BUILD_TEXT_FIELD_NUMBER: _ClassVar[int]
    BUILD_NOTE_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    sources: _containers.RepeatedCompositeFieldContainer[FuzzSource]
    build_text: str
    build_note: str
    unavailable: str
    def __init__(self, sources: _Optional[_Iterable[_Union[FuzzSource, _Mapping]]] = ..., build_text: _Optional[str] = ..., build_note: _Optional[str] = ..., unavailable: _Optional[str] = ...) -> None: ...

class FuzzSource(_message.Message):
    __slots__ = ("bus", "text", "offered", "why_not")
    BUS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    OFFERED_FIELD_NUMBER: _ClassVar[int]
    WHY_NOT_FIELD_NUMBER: _ClassVar[int]
    bus: str
    text: str
    offered: bool
    why_not: str
    def __init__(self, bus: _Optional[str] = ..., text: _Optional[str] = ..., offered: _Optional[bool] = ..., why_not: _Optional[str] = ...) -> None: ...

class FuzzingStart(_message.Message):
    __slots__ = ("for_s", "buses", "seed")
    FOR_S_FIELD_NUMBER: _ClassVar[int]
    BUSES_FIELD_NUMBER: _ClassVar[int]
    SEED_FIELD_NUMBER: _ClassVar[int]
    for_s: int
    buses: _containers.RepeatedScalarFieldContainer[str]
    seed: int
    def __init__(self, for_s: _Optional[int] = ..., buses: _Optional[_Iterable[str]] = ..., seed: _Optional[int] = ...) -> None: ...

class FuzzingStarted(_message.Message):
    __slots__ = ("ack", "run_id")
    ACK_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    run_id: int
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., run_id: _Optional[int] = ...) -> None: ...

class FuzzingChoice(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    def __init__(self, run_id: _Optional[int] = ...) -> None: ...

class FuzzingView(_message.Message):
    __slots__ = ("run_id", "phase", "state_text", "part_done", "progress_text", "findings", "problem_text", "searches", "new_count", "replay")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    STATE_TEXT_FIELD_NUMBER: _ClassVar[int]
    PART_DONE_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_TEXT_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_TEXT_FIELD_NUMBER: _ClassVar[int]
    SEARCHES_FIELD_NUMBER: _ClassVar[int]
    NEW_COUNT_FIELD_NUMBER: _ClassVar[int]
    REPLAY_FIELD_NUMBER: _ClassVar[int]
    run_id: int
    phase: FuzzPhase
    state_text: str
    part_done: float
    progress_text: str
    findings: _containers.RepeatedCompositeFieldContainer[FuzzFinding]
    problem_text: str
    searches: bool
    new_count: int
    replay: ReplayView
    def __init__(self, run_id: _Optional[int] = ..., phase: _Optional[_Union[FuzzPhase, str]] = ..., state_text: _Optional[str] = ..., part_done: _Optional[float] = ..., progress_text: _Optional[str] = ..., findings: _Optional[_Iterable[_Union[FuzzFinding, _Mapping]]] = ..., problem_text: _Optional[str] = ..., searches: _Optional[bool] = ..., new_count: _Optional[int] = ..., replay: _Optional[_Union[ReplayView, _Mapping]] = ...) -> None: ...

class FuzzFinding(_message.Message):
    __slots__ = ("file", "title_text", "reason_text", "state", "state_hint", "place", "frames", "stimuli", "fails_at_us", "report_text", "found_at_s", "replay_unavailable", "play_unavailable", "note_text", "input_text")
    FILE_FIELD_NUMBER: _ClassVar[int]
    TITLE_TEXT_FIELD_NUMBER: _ClassVar[int]
    REASON_TEXT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_HINT_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    STIMULI_FIELD_NUMBER: _ClassVar[int]
    FAILS_AT_US_FIELD_NUMBER: _ClassVar[int]
    REPORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    FOUND_AT_S_FIELD_NUMBER: _ClassVar[int]
    REPLAY_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    PLAY_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    NOTE_TEXT_FIELD_NUMBER: _ClassVar[int]
    INPUT_TEXT_FIELD_NUMBER: _ClassVar[int]
    file: str
    title_text: str
    reason_text: str
    state: FindingState
    state_hint: str
    place: CodePlace
    frames: _containers.RepeatedCompositeFieldContainer[DebugFrame]
    stimuli: _containers.RepeatedCompositeFieldContainer[FuzzStimulus]
    fails_at_us: int
    report_text: str
    found_at_s: int
    replay_unavailable: str
    play_unavailable: str
    note_text: str
    input_text: str
    def __init__(self, file: _Optional[str] = ..., title_text: _Optional[str] = ..., reason_text: _Optional[str] = ..., state: _Optional[_Union[FindingState, str]] = ..., state_hint: _Optional[str] = ..., place: _Optional[_Union[CodePlace, _Mapping]] = ..., frames: _Optional[_Iterable[_Union[DebugFrame, _Mapping]]] = ..., stimuli: _Optional[_Iterable[_Union[FuzzStimulus, _Mapping]]] = ..., fails_at_us: _Optional[int] = ..., report_text: _Optional[str] = ..., found_at_s: _Optional[int] = ..., replay_unavailable: _Optional[str] = ..., play_unavailable: _Optional[str] = ..., note_text: _Optional[str] = ..., input_text: _Optional[str] = ...) -> None: ...

class FuzzStimulus(_message.Message):
    __slots__ = ("at_us", "where", "what_text")
    AT_US_FIELD_NUMBER: _ClassVar[int]
    WHERE_FIELD_NUMBER: _ClassVar[int]
    WHAT_TEXT_FIELD_NUMBER: _ClassVar[int]
    at_us: int
    where: str
    what_text: str
    def __init__(self, at_us: _Optional[int] = ..., where: _Optional[str] = ..., what_text: _Optional[str] = ...) -> None: ...

class FindingChoice(_message.Message):
    __slots__ = ("file", "toml_text", "discard_state")
    FILE_FIELD_NUMBER: _ClassVar[int]
    TOML_TEXT_FIELD_NUMBER: _ClassVar[int]
    DISCARD_STATE_FIELD_NUMBER: _ClassVar[int]
    file: str
    toml_text: str
    discard_state: bool
    def __init__(self, file: _Optional[str] = ..., toml_text: _Optional[str] = ..., discard_state: _Optional[bool] = ...) -> None: ...

class ReplayAnswer(_message.Message):
    __slots__ = ("ack", "question_text")
    ACK_FIELD_NUMBER: _ClassVar[int]
    QUESTION_TEXT_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    question_text: str
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., question_text: _Optional[str] = ...) -> None: ...

class ReplayView(_message.Message):
    __slots__ = ("file", "phase", "text", "held_at_us")
    FILE_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    HELD_AT_US_FIELD_NUMBER: _ClassVar[int]
    file: str
    phase: ReplayPhase
    text: str
    held_at_us: int
    def __init__(self, file: _Optional[str] = ..., phase: _Optional[_Union[ReplayPhase, str]] = ..., text: _Optional[str] = ..., held_at_us: _Optional[int] = ...) -> None: ...

class FindingKept(_message.Message):
    __slots__ = ("ack", "file")
    ACK_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    ack: Ack
    file: str
    def __init__(self, ack: _Optional[_Union[Ack, _Mapping]] = ..., file: _Optional[str] = ...) -> None: ...
