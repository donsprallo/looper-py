# Testing firmware on a board (HIL)

**The question.** The firmware passes in the simulation. Does it also run on
the board: does it start, does it drive the pin the peripheral should drive,
does it say what it should on its debug channel, and does it stay out of a
fault?

**Why it is worth a test.** A simulation answers for the firmware's logic; a
board answers for the chip -- clocks, peripherals, memory. The same pytest
that checks the simulation can attach to the board at a debug probe, flash it,
and check this too: a *hardware-in-the-loop* (HIL) test.

```{admonition} looper Pro
:class: important
Everything on this page is **looper Pro**, part *hardware*, and needs a debug
probe. Without a licence the calls raise `looper.ProFeatureLockedError`. Called
on a simulation, the board calls raise `looper.SimulationRefusedError` with the
server's sentence. What the window shows of the same board is in the handbook
of looper-gui: {rs}`A real board <gui/hardware.html>`.
```

## Prerequisite

A `looper.toml` with a `[target]` section for the chip and the ELF -- built
with your own toolchain, with debug information:

```toml
[target]
chip = "STM32L152RETx"
elf = "build/arm/nucleo_debug.elf"
svd = "STM32L151.svd"        # for board.registers(), see below
```

`looper-srv probes` lists the probes the computer sees. The tests below use a
Nucleo board whose firmware has a global `counter` that the main loop counts
up, a `blink_ms` that sets the LED's rate, a `trigger_fault` that makes it
fault on purpose (1 is a bus error), and a `printf` over RTT that says
`tick n` once a second.

## Attach to the board

```python
import time

import pytest
import looper


@pytest.fixture(scope="module")
def board():
    with looper.attach_board("nucleo/looper.toml", flash=True) as attached:
        yield attached
```

`attach_board` starts `looper-srv hardware` the way `looper.run` starts a
simulation, and returns a `Simulation` of the board. `flash=True` writes the
ELF, verifies it and starts it before the first call; without it the board
keeps the firmware it has. `probe="0483:3752"` names a probe when two are
connected (otherwise `[target] probe`, or the only one). Closing it lets go of
the probe; **the board runs on**.

A board has no virtual clock: time is the board's, so a test **waits** instead
of `advance`:

```python
def wait_until(condition, timeout_s=5.0):
    """True when the condition held within the time, else False."""
    give_up_at = time.monotonic() + timeout_s
    while time.monotonic() < give_up_at:
        if condition():
            return True
        time.sleep(0.05)
    return False
```

## Is it running, and not in a fault?

```python
def test_it_runs_and_has_not_faulted(board):
    target = board.target()
    assert target.core_state == "running", target.problem_text
    assert target.fault is None
```

`board.target()` is a `Target`: the chip, `core_state` (`running`, `halted`,
`reset`, `locked_up` or `detached`), and -- while halted -- where it stands in
`pc_text` and `halt_reason_text`. `problem_text` says why no board is attached.
**`fault`** is a `BoardFault` while the core stands in a fault handler or is
locked up, and `None` otherwise: the one line that turns every test into a
fault detector. It carries what the window shows in its banner and its Fault
tab: `kind`, `title`, `short`, the `bits` set, `fault_address` and its text,
`stacked_place` (the line of the stacked PC) and `advice`. A failing test then
says what happened:

```python
assert board.target().fault is None, board.target().fault.title
```

```text
AssertionError: HardFault, escalated from a BusFault: precise data bus error at main.c:81
```

## Write a variable, check the effect

`write_variable` works on a board as in a simulation: watch the variable, then
write its `channel_id`. On a board it writes the chip's **RAM only**:

```python
def variable(board, path):
    return next(one for one in board.variables() if one.path == path)


def test_blink_rate_can_be_changed_on_the_running_board(board):
    watch = board.watch_variable(variable(board, "blink_ms").variable_id)
    board.write_variable(watch.channel_id, 100.0)
    assert wait_until(lambda: board.watches()[0].value == 100.0)
    board.remove_watch(watch.channel_id)
```

What the server refuses, it refuses with a sentence in
`looper.SimulationRefusedError`: a global that lies in the flash (*firmware_version
lies in flash; looper writes RAM only.*), a **bit field** while the core runs
(halt first), and a value that does not fit (*300 does not fit trigger_fault: it
holds 0 to 255 (unsigned 1 B).*). A write cannot be planned for a later time on
a board. The same rules are in {rs}`Writing on a board <gui/hardware.html#writing-on-a-board>`.

## Read a peripheral register

`board.registers()` reads the chip's peripheral registers by the names of the
SVD file named in `[target] svd`. It is **read only**:

```python
def test_the_led_pin_is_an_output_and_the_clock_is_on(board):
    registers = board.registers()
    assert registers.available, registers.unavailable_text

    assert registers.read("RCC.AHBENR").field("GPIOAEN").value == 1
    moder = registers.read("GPIOA.MODER")
    assert moder.field("MODER5").value == 1          # PA5 is an output


def test_the_led_level_reaches_the_pin(board):
    levels = set()
    for _ in range(40):
        levels.add(board.registers().read("GPIOA.IDR").field("IDR5").value)
        time.sleep(0.05)
    assert levels == {0, 1}                          # it blinks
```

`read` returns a `RegisterValue`: `raw`, `display_value` (`0x0000_0020`),
`fields` -- each a `FieldValue` with the server's `value_text` -- and
`field("IDR5")` for one by name. `problem_text` warns of a reading that cannot
mean much, such as a peripheral whose clock is off. A register whose reading
**changes the chip** (a status register that clears on read) comes back with
`read` False unless you ask with `with_side_effects=True`:

```python
status = board.registers().read("USART2.SR", with_side_effects=True)
```

ST's own SVD files have no `readAction`, so the server also treats the data and
status registers of a USART, UART, LPUART, SPI and I2C (`DR`, `RDR`, `SR`,
`SR1`, `SR2` and the like) as ones whose reading changes the chip; the
register's `side_effect_text` says which rule applies. Other registers that
clear on read cannot be told from harmless ones. Without an SVD, `registers.available` is False and
`unavailable_text` says to name one. A name that the map does not have raises
`KeyError`.

## Read the firmware's RTT output

`board.rtt()` is a channel of SEGGER RTT: the firmware's output without a UART.
`expect_line` waits for a line:

```python
def test_the_firmware_says_tick_once_a_second(board):
    rtt = board.rtt()                                 # channel 0
    first = rtt.expect_line(r"tick (\d+)", timeout_s=3.0)
    second = rtt.expect_line(r"tick (\d+)", timeout_s=3.0)
    assert int(second.split()[1]) == int(first.split()[1]) + 1


def test_the_command_line_answers(board):
    rtt = board.rtt()
    rtt.write("status
")                             # the down channel of the same number
    rtt.expect_line("ok")
```

Each `expect_line` goes on after the line the last one matched. It raises
`TimeoutError` when nothing matched, and the message says what the server found
of the control block -- for instance that the ELF has no `_SEGGER_RTT` and none
was found in RAM. `read_text(since=0)` returns everything the channel has said,
and `write` raises `SimulationRefusedError` where the firmware has no down
channel of that number. `rtt.control_block()` is the block and its channels
(`RttBlock`). Each `RttChannelInfo` has the server's words: `text` ("RTT 0 · Terminal · 1.2 kB"),
`short_text` (the name without the size) and `no_down_text`, which says why nothing can
be written to an up channel without a down channel and is empty otherwise.

## Expect a fault, and decode it

A test of the fault handling makes the firmware fault and reads the analysis:

```python
def test_a_bad_pointer_ends_in_a_precise_bus_error(board):
    watch = board.watch_variable(variable(board, "trigger_fault").variable_id)
    board.write_variable(watch.channel_id, 1.0)

    assert wait_until(lambda: board.target().fault is not None)
    fault = board.target().fault
    assert fault.bit("PRECISERR").register == "CFSR.BFSR"
    assert "counter" in fault.fault_address_text
    assert fault.stacked_place[0].endswith("main.c")
```

By default the core halts on **entering** the fault handler (`[target]
catch_faults = true`), so the firmware's own handler has not yet run over the
evidence. A fault is not undone by the test: reset the board before the next one
-- the window's **Reset board**, or flash again with `attach_board(flash=True)`.

## What a board test cannot do

- **It does not wait in simulated time.** There is no virtual clock; waiting is
  `time.sleep`, and timing is as exact as the board and the probe.
- **No pins, no signals, no expectations on the stream of a simulation.** Those
  are the simulation's. A board test checks variables, registers, RTT and the
  state of the core.
- **A fake probe for trying out the test itself**, without a board, is for the
  people who work on looper: a debug build of `looper-srv` serves the probes
  `fake`, `fake-fault` and `fake-lockup`, which `attach_board(probe="fake")`
  names; see {rs}`Debugging on a board <gui/board-debugging.html#trying-it-without-a-board>`.

## See also

- the [API reference](../reference/api.md#a-real-board-pro) -- `attach_board`, `Target`, `BoardFault`, `Registers`, `RttChannel`;
- {rs}`A real board <gui/hardware.html>`, {rs}`Registers <gui/registers.html>` and {rs}`the Terminal's RTT <gui/terminal.html#rtt-on-a-board>` -- the same board, in the window.
