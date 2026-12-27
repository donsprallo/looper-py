# looper-py

The Python library tests are written with for [`looper`](../looper-srv)
simulations: start a simulation or attach to a running one, set the scene,
let time pass, and say what should then be true. The repository is
`looper-py`; what a test imports is `looper`.

```python
import looper


def test_pressing_the_button_makes_the_led_blink_faster():
    with looper.run("../looper-docs/examples/blinky/looper.toml", virtual=True) as simulation:
        button = next(pin for pin in simulation.pins() if pin.name == "BUTTON_MODE")
        simulation.toggle_pin(button.pin_id)

        check = simulation.expect()
        check.call("adapter_blinky_gpio_set").happened_at_least(9)
        check.stack().no_deeper_than(64)

        report = check.evaluate(for_seconds=1.0)
        assert report, report.summary
```

A failure says what was expected and what was seen:

```text
1 of 2 met
FAIL  adapter_blinky_gpio_set: expected at least 9 calls, saw 2
ok    the stack: expected at most 64 frames, saw 11 frames at the deepest
```

## How it reaches a simulation

```text
your test (looper)            looper-srv                     your firmware
+------------------+  gRPC   +-------------------------+ pipes +-------------+
| Simulation       | ------> | looper-srv run          | ----> | simulation  |
| Expectations     | <------ |  use cases -> contract  | <---- | (looper-rt) |
+------------------+         +-------------------------+       +-------------+
        inspector contract: looper_inspector.proto
```

The library speaks the inspector contract that `looper-srv run` serves, and
imports nothing of looper's server. That is what lets a test and the window
of [`looper-gui`](../looper-gui) look at one simulation together.

| Call | What it does |
| --- | --- |
| `looper.run(definition, virtual=..., build=..., server=...)` | starts `looper-srv run` for a build definition and attaches to it; closing stops it |
| `looper.connect(address)` | attaches to a `looper-srv run` that is already serving |
| `looper.run_bench("bench.toml", build=..., state=..., server=...)` | starts `looper-srv run --bench` for devices whose CAN buses are joined (Pro) and attaches to each device's server; `bench.member("gateway")` is a `Simulation`, `bench.advance(s)`, `bench.hold()` and `bench.state()` act on the whole bench |

The command that runs the server is looked up in this order: the argument
`server=`, the `LOOPER_SRV` environment variable, and then `looper-srv` on the
`PATH`, for example `LOOPER_SRV=../looper-srv/target/release/looper-srv`. The
old names `looper_cli=` and `LOOPER_CLI` are deprecated: they still work, with
a `DeprecationWarning`. A server that cannot be started, or that cannot build
the simulation, raises `looper.ServerStartError` (formerly `LooperCliError`,
which remains as a deprecated alias).

## What a test can do

| On `simulation` | |
| --- | --- |
| `firmware_name`, `definition_path` | what the server said about it |
| `clock_mode`, `simulated_seconds`, `advance(seconds)`, `advance_microseconds(us)` | how the clock goes (halted, paced or max), where it is, and running a halted one for a span |
| `pins()`, `toggle_pin(pin_id)` | the pins, and driving an input |
| `pwms()`, `pwm(name)` | the PWM outputs of `contract.toml` with their state now: `.duty`, `.frequency_hz`, `.enabled`, `.text`; a half bridge's `.leg` and `.deadtime_ns` |
| `board()`, `board_state()` | the device as a block diagram -- MCU, ports with what drives and reads them, buses with their taps, devices, notes, `revision` -- and its live state: levels, values, exchanges per tap and per bus |
| `apply_signal(channel_id, looper.Signal(...))` | a generated signal on an analog input |
| `apply_signal_graph(looper.SignalGraph()...)`, `signal_graph()` | a graph of generators, operations, comparators, limits (`.limit(key, in, low=..., high=...)`, each limit a number or a node it links) and slew rates (`.slew_rate(key, in, rise=..., fall=...)`, in units per second) on inputs and pins, and what each block gives now, a limit's `fault_text` among it |
| `inputs.set_fault("POT", "SHORT_TO_GROUND")`, `inputs.clear_fault("POT")` | a fault at a pin or an analog input: `STUCK`, `SHORT_TO_GROUND`, `SHORT_TO_SUPPLY` or `OPEN`, with `value=` what it reads; it holds against graph, signal and drive until cleared, through resets and restarts |
| `send_bus_message(looper.BusMessage(...))` | one message onto a bus |
| `exchanges(since)`, `read_events(since)` | reading the recorded traffic back, exchange by exchange or page by page. **A page can have holes: check `page.lost` (`lost.total`, by where) in every loop**; the first page that reports a loss also raises a `RuntimeWarning` |
| `pin_edges(name, since_us=...)` | when a pin changed level, oldest first, once the recording caught up with the clock |
| `calls(function, since_us=...)` | the firmware's calls into the hardware layer in their order, each with its moment and its line |
| `tasks()`, `task_switches(since_us=...)` | the tasks of the firmware's RTOS with their priority, entry function and stack, and every switch between them with its reason |
| `bus_records(bus, sender=..., since=...)` | a bus's recorded frames once the recording caught up with the clock; on a bench each names its sender (`sender_device`, `sender_text`) and who acknowledged it (`acknowledged_by_text`) |
| `open_breakout(bus, as_=..., port=...)`, `breakouts()`, `breakout_kinds(bus)`, `change_breakout(...)`, `close_breakout(...)` | a UART port, a CAN bus or an Ethernet bus opened on the host -- TCP for pyserial `socket://`, socketcand for python-can, UDP with a MAC frame a datagram, a pty, a COM pair -- so that a program there talks to the firmware; what it sent is recorded as sent by `host` (`bus_records(bus, sender="host")`) |
| `bench_state()`, `join_candidates(bus)`, `join_bus(bus, candidate)`, `wait_for_bench()`, `leave_bench()` | the bench this device is on, and joining another running simulation's bus or leaving (Pro) |
| `clear_recordings()`, `clear_measurements()` | throwing away what was recorded and counted, between two phases of a test |
| `watch_variable(variable_id, format="hex")`, `format_watch(channel_id, format)` | a global's value written as natural, decimal, hex, binary or a character; only `display_value` follows |
| `footprint()` | the firmware's size on the target from the cross ELF: regions against their budgets, files, symbols |
| `packages()` | the packages the project imports with version, commit and origin, whether the next build finds them, and the command that helps if not |
| `run_state()`, `timings()`, `memory()` | the run, the call counts and the heap and stack as they stand; `memory().heap.site(function)` is what a function still holds |
| `expect_used(module)`, `architect.module_usage()` | a module, or any of a layer (`"layer:bsp"`), ran in this run: needs `looper.run(..., counting=True)` (Pro) |
| `architect.contexts()`, `.stack(context)`, `.functions()`, `.state_machine(name)`, `.follow(name)` | what the project's code is made of: tasks and ISRs with what they share, the most stack each can need, the functions' measures, a state machine and its run (Pro) |
| `expect()` | begin declaring what should be true |
| `triggers.arm(looper.Edge(pin_id), ...)`, `triggers.current(trigger)`, `triggers.disarm_own()` | have the simulation watch for a pin edge, pattern, pulse width, value or the states of PWM legs (`triggers.legs({"W": PwmLeg.OFF})`), and read when it fired |

| Subject | Expectation |
| --- | --- |
| `check.channel(id, name)` | `stays_between(low, high)`, `reaches(value, tolerance, within_seconds)` |
| `check.bus(id, name)` | `nothing_refused()`, `carried_at_least(count)` |
| `check.call(function)` | `was_answered()`, `happened_at_least(count)`, `happened_at(hertz, tolerance)` |
| `check.pwm(name)` | `duty_between(low, high)`, `frequency(hertz, tol)`, `reaches_duty(duty, within_s)`, `stays_off()`, `takes_legs(*legs)` -- the states a half bridge takes, one straight after the other |
| `check.commutation("U", "V", "W")` | `follows(looper.SIX_STEP_FORWARD)` -- the phases of a motor commutate in the table's order, one electrical turn at least |
| `check.pin(name)` | `pulse_width_between(low, high, unit="us")`, `frequency_between(low_hz, high_hz)` |
| `check.memory()` | `never_allocates()`, `peak_below(bytes)`, `nothing_leaked()` |
| `check.footprint()` | `within_budget()`, `within_budget("RAM")` -- the cross build fits its budgets |
| `check.stack()` | `no_deeper_than(frames)`, `stays_below(bytes)` |
| `check.firmware_is_alive()` | the firmware still reaches the adapter |

`evaluate(for_seconds)` clears the recordings and measurements, lets the
window pass -- a halted clock is run for it, a clock that runs by itself is
waited out -- reads everything back once and checks every expectation against
it. The clearing reaches every client of the simulation, a window included:
there is one simulation, and a clear starts a new recording for all of them.

For property tests, `looper.strategies` draws bus messages field by field for
[Hypothesis](https://hypothesis.readthedocs.io) and shrinks a failure to the
smallest message. It needs the extra `looper-py[hypothesis]`.

A refusal -- a pin the firmware drives, a clock that is not halted asked to
advance -- raises `looper.SimulationRefusedError` with the server's own words;
a simulation that stopped answering raises `looper.SimulationUnreachableError`.
The library speaks version 3 of the inspector contract.

## Documentation

The handbook in `docs/` explains what the library can answer about a firmware
and how, with recipes for concrete questions:

```console
$ uv run --group docs sphinx-build -W docs docs/_build
```

The figures are drawn by `docs/draw_figures.py`.

## Development

```console
$ uv sync
$ uv run python tests/in_parallel.py   # the whole suite, over 8 workers
$ uv run pytest tests/test_starting.py # a file, or the whole suite one test after the other
$ uv run ruff check src tests && uv run mypy
```

The tests under `tests/integration` start looper-srv (`LOOPER_SRV_EXE`, by
default the debug build of a `looper-srv` checkout beside this one) and build
and run the test firmware in `fixtures/` of a `looper-docs` checkout beside this
one (`LOOPER_FIXTURES` points elsewhere); they skip without it or without a C
compiler. The breakout examples there talk to the firmware through pyserial
and python-can, both in the dev group; they skip without them. looper-core is
not started, not even as a reference.

`tests/in_parallel.py` runs pytest twice: over the workers (`-n 6` for another
number) everything that is not marked `alone`, then what is, one test after the
other, because it compares simulated with real time. Other arguments go to both
runs, such as `-k can`. A worker builds and runs the firmware in a copy of
looper-docs of its own (`tests/worker_tree.py`), in `looper-test-trees` of the
temporary folder (`LOOPER_TEST_TREES` names another place; keep its path short,
since the tools stop at 260 characters). The copies stay, so that only the first
run builds everything (a worker gets the files it had last time), and may be
deleted at any time. A test that changes a project copies it with `project_copy`
(`tests/project_copies.py`), which keeps the compiled objects of the last run. A
file that needs a quiet machine is entered in `ALONE` in `tests/conftest.py`
with the reason; a test that fails only among others usually shares something it
should not.

The contract is `src/looper/infrastructure/contract/looper_inspector.proto`,
a copy of the schema in `looper-srv`; `tests/test_contract_in_step.py` fails
when the two differ. After copying it over:

```console
$ uv run python scripts/generate_contract.py
```

How the code is organised, and the rules it keeps, is in `CLAUDE.md`.
