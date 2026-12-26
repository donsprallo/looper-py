# API reference

Everything a test needs is importable from `looper` itself:

```python
import looper

looper.run, looper.connect                        # reaching a simulation
looper.Simulation, looper.Expectations            # what you work with
looper.Signal, looper.BusMessage                  # what you send
looper.Pin, looper.Channel, looper.Bus            # what you read
looper.EthernetFrame, looper.RecordedFrame, looper.EthernetLoss, looper.mac_address  # Ethernet frames, sent and read
looper.BusDecoder, looper.BusSignal, looper.DecoderState  # the signals of a DBC as channels
looper.Variable, looper.Watch, looper.WatchFormat   # the firmware's variables
looper.Footprint, looper.Region                   # the firmware's size on the target
looper.ExpectationReport, looper.Outcome          # what comes back
looper.ClockMode
looper.Triggers, looper.Trigger                   # arming and reading triggers
looper.Edge, looper.Pattern, looper.EdgeWhile     # trigger conditions
looper.Width, looper.Quiet, looper.Value
looper.ExchangeCondition, looper.AnalogCondition  # trigger conditions on a bus's content and an analog level
looper.SequenceCondition                          # a trigger condition: one condition, then another within a window
looper.Exchange                                   # an exchange the stream recorded
looper.CallSite, looper.PinChange                 # the line of the firmware behind an event
looper.FirmwareCall                               # a call of the firmware into its hardware layer
looper.Tasks, looper.Task, looper.TaskSwitch      # the tasks of the firmware's RTOS
looper.PinLevel, looper.Polarity, looper.Comparison
looper.TriggerMode, looper.TriggerState
looper.SimulationRefusedError, looper.SimulationUnreachableError
looper.ServerStartError, looper.ContractMismatchError  # LooperCliError: deprecated alias
looper.Packages, looper.Package                   # what the project imports
looper.RebuildFailedError                         # a rebuild that failed, with the command that helps
looper.ProFeatureLockedError                        # a looper Pro part without a licence
looper.Profile, looper.ProfileEntry               # where the time went
looper.Findings, looper.Finding, looper.Dependency  # what the architecture analysis found (Pro)
looper.Architect, looper.CodeContexts, looper.StackBounds  # what the project's code is made of (Pro)
looper.CodeFunctions, looper.StateMachine
looper.RunUsage, looper.ModuleUsage                # which modules a run used (Pro)
looper.SignalGraph, looper.SignalNodeKind         # a graph of signals and models
looper.SchematicFindings, looper.SchematicFinding  # the board's schematic checked against the files (Pro)
looper.BoardSource, looper.DefinitionPlace, looper.UnusedComponent  # where a board's parts come from
looper.BusReceived, looper.Sequence, looper.Fault, looper.ChainRun  # chains: conditions, logic, actions
looper.Life, looper.LifeDump, looper.Lives        # the firmware's boots
looper.ResetMark, looper.FlashMark                # resets and flash operations in the stream
looper.Retained, looper.Flash, looper.FlashPartition  # what survives a reset
looper.NodeOutput, looper.SignalModel, looper.ModelParameter
looper.CompareSettings, looper.SignalGraphState, looper.GraphProbe, looper.PinTargetState  # the applied graph
looper.SampleMode, looper.SampleSettings, looper.TableFile  # sample and hold, a table read by the server
looper.LimitSettings, looper.SlewSettings          # a limit's limits, a slew rate's rates
looper.Starters, looper.Starter, looper.StarterNeeds  # the graphs to begin with
looper.PinDelay                                   # the delay between two pins a window measures
looper.SignalLabel, looper.LabelState, looper.BlockState, looper.GraphCapacity  # labels and what runs
looper.SwitchGroup, looper.GroupDo, looper.ChainGroupState, looper.GraphSwitchMark  # switching groups
looper.TimeModel, looper.TimeModelParameter, looper.ActiveTimeModel  # time models
looper.PwmOutput, looper.PwmOutputs               # the PWM outputs of contract.toml
looper.PwmLeg, looper.SIX_STEP_FORWARD, looper.SIX_STEP_BACKWARD  # half bridges and commutation tables
looper.attach_board                               # a board at a debug probe (Pro)
looper.Target, looper.BoardFault, looper.FaultBit # what its core does, and a fault decoded
looper.Registers, looper.RegisterValue, looper.FieldValue  # the chip's peripheral registers
looper.RttChannel, looper.RttBlock                # the firmware's RTT channels
looper.run_bench, looper.Bench                    # devices with joined buses on one clock (Pro)
looper.BenchState, looper.BenchDevice, looper.BenchPhase, looper.JoinedBus, looper.BenchMark
looper.JoinCandidates, looper.JoinCandidate, looper.JoinBusChoice  # joining from a running simulation
looper.BenchProLockedError                        # a bench refused for want of a licence
```

## Reaching a simulation

```{eval-rst}
.. autofunction:: looper.run

.. autofunction:: looper.connect
```

## The simulation

```{eval-rst}
.. autoclass:: looper.Simulation
   :members:
   :inherited-members:
   :exclude-members: __init__
```

## Expectations

```{eval-rst}
.. autoclass:: looper.Expectations
   :members: channel, bus, ethernet, call, memory, footprint, stack, reset, flash, boot_chain, firmware_is_alive, add, evaluate

.. autoclass:: looper.application.subjects.ChannelExpectation
   :members:

.. autoclass:: looper.application.subjects.CallExpectation
   :members:

.. autoclass:: looper.application.subjects.MemoryExpectation
   :members:

.. autoclass:: looper.application.subjects.FootprintExpectation
   :members:

.. autoclass:: looper.application.subjects.StackExpectation
   :members:

.. autoclass:: looper.application.subjects.BusExpectation
   :members:

.. autoclass:: looper.application.subjects.MessageExpectation
   :members:

.. autoclass:: looper.application.ethernet_subjects.EthernetExpectation
   :members:

.. autoclass:: looper.application.subjects.ProfileExpectation
   :members:

.. autoclass:: looper.application.subjects.ResetExpectation
   :members:

.. autoclass:: looper.application.subjects.FlashExpectation
   :members:

.. autoclass:: looper.application.subjects.PartitionExpectation
   :members:

.. autoclass:: looper.application.subjects.BootChainExpectation
   :members:
```

## What comes back

```{eval-rst}
.. autoclass:: looper.ExpectationReport
   :members:

.. autoclass:: looper.Outcome
   :members:
```

## What you send and read

```{eval-rst}
.. autoclass:: looper.Signal
   :members: pulse, table, from_csv, levels

.. autoclass:: looper.BusMessage

.. autoclass:: looper.Pin

.. autoclass:: looper.Channel

.. autoclass:: looper.Bus

.. autoclass:: looper.Exchange
   :members:

.. autoclass:: looper.Ethernet
   :members:

.. autoclass:: looper.EthernetFrame
   :members: raw

.. autoclass:: looper.RecordedFrame
   :members: is_cut

.. autoclass:: looper.EthernetLoss
   :members:
   :undoc-members:

.. autofunction:: looper.mac_address

.. autoclass:: looper.BusDecoder

.. autoclass:: looper.BusSignal

.. autoclass:: looper.DecoderState

.. autoclass:: looper.CallSite
   :members:

.. autoclass:: looper.PinChange
   :members:

.. autoclass:: looper.EventPage

.. autoclass:: looper.RunStatus

.. autoclass:: looper.Halt

.. autoclass:: looper.TimeModel

.. autoclass:: looper.TimeModelParameter

.. autoclass:: looper.ActiveTimeModel
   :members:

.. autoclass:: looper.CallTiming
   :members:

.. autoclass:: looper.MemoryUsage

.. autoclass:: looper.HeapUsage
   :members: site

.. autoclass:: looper.HeapSite

.. autoclass:: looper.Variable

.. autoclass:: looper.Watch

.. autoclass:: looper.ClockMode
   :members:
   :undoc-members:
```

## The profile and the findings

`simulation.profile()` returns a `Profile`, `simulation.findings()` a
`Findings`; the guide [The profile and the
findings](../guides/profile-and-findings.md) explains how they are used.

```{eval-rst}
.. autoclass:: looper.Profile
   :members: heaviest_first, heaviest, entry

.. autoclass:: looper.ProfileEntry

.. autoclass:: looper.Findings
   :members: of_kind, new, between

.. autoclass:: looper.Finding
   :members: is_new, is_accepted

.. autoclass:: looper.Dependency
```

## The Architect's views

`simulation.architect` (looper Pro) reads the project's code; the guide [The
profile and the
findings](../guides/profile-and-findings.md#what-the-code-is-made-of-looper-pro)
explains how the views are used.

```{eval-rst}
.. autoclass:: looper.Architect
   :members:

.. autoclass:: looper.CodeContexts
   :members: context, shared_variable

.. autoclass:: looper.CodeContext

.. autoclass:: looper.SharedVariable

.. autoclass:: looper.SharedAccess

.. autoclass:: looper.StackBounds
   :members: of

.. autoclass:: looper.StackBound

.. autoclass:: looper.StackFrame

.. autoclass:: looper.CodeFunctions
   :members: names, function

.. autoclass:: looper.CodeFunction
   :members: measure

.. autoclass:: looper.CodeMeasure

.. autoclass:: looper.RunUsage
   :members: unused, module, failure_text

.. autoclass:: looper.ModuleUsage

.. autoclass:: looper.ModuleState
   :members:

.. autoclass:: looper.FunctionUsage

.. autoclass:: looper.StateMachine
   :members: initial, current, reached, leads

.. autoclass:: looper.MachineState

.. autoclass:: looper.MachineTransition
```

## Resets, boots and memories

`simulation.reset()` resets the firmware, `simulation.lives()` and
`simulation.life(n)` read its boots, `simulation.retained()` and
`simulation.flash()` reach what survives a reset; the guide [Resets, boots and the
memories](../guides/resets-and-memories.md) explains how they are used.

```{eval-rst}
.. autoclass:: looper.Life

.. autoclass:: looper.LifeDump

.. autoclass:: looper.Lives

.. autoclass:: looper.Retained
   :members:

.. autoclass:: looper.Flash
   :members:

.. autoclass:: looper.FlashPartition
   :members:

.. autoclass:: looper.ResetMark

.. autoclass:: looper.FlashMark
```

## The recording, by kind

What happened, read back after the run, oldest first. Each call waits until the
recording has caught up with the clock, so that it can follow `advance`
directly; `since_us` leaves out what was before that simulated microsecond. A
recording with holes raises a `RuntimeWarning` that counts what is missing, each
time it is read.

`simulation.pin_edges(name)` is every change of a pin's level, as `PinChange`:

```python
simulation.advance(3.0)
edges = simulation.pin_edges("LED_STATUS", since_us=1_000_000)
pauses = {later.sim_us - earlier.sim_us for earlier, later in zip(edges, edges[1:])}
assert pauses == {500_000}
```

The recording begins with the level the firmware set the pin up with.

`simulation.calls()` is the journal of the firmware's calls into the hardware
layer, `simulation.calls("adapter_blinky_gpio_set")` those of one function.
`timings()` counts; this says in which order and when, and from which line:

```python
first = simulation.calls()[:2]
assert [call.function for call in first] == ["adapter_blinky_millis", "adapter_blinky_gpio_set"]

later = simulation.calls("adapter_blinky_gpio_set", since_us=100_000)[0]
line = simulation.call_sites([later.call_site])[later.call_site].place_text
```

The journal needs `record_calls = true` in `looper.toml` and is empty without.

```{eval-rst}
.. autoclass:: looper.FirmwareCall
```

## Packages

`simulation.packages()` lists the packages `looper.toml` imports, whether the
**next** build finds them, and what to type if it does not. It is free, reads
the server's disk alone and fetches nothing:

```python
packages = simulation.packages()
assert packages.state == "fits", f"{packages.problem} Run: {packages.command}"
assert packages.named("looper-chips").version == "0.3.0"
```

The running simulation keeps what it was built with. When the packages stop the
build of `simulation.restart(rebuild=True)`, it raises `RebuildFailedError`, a
`SimulationRefusedError` whose `command` is what helps, such as `looper-srv deps
update`. `SignalModel.package` and `BoardNode.package_text` name the package a
model or a device comes from. A server without packages does not know the call:
`"packages"` is then missing in `simulation.description.capabilities`.

```{eval-rst}
.. autoclass:: looper.Packages
   :members: named

.. autoclass:: looper.Package
```

## The tasks of an RTOS

`simulation.tasks()` reads the tasks as they stand,
`simulation.task_switches(since_us)` the recorded switches between them; the
guide [The tasks of an RTOS](../guides/tasks.md) explains how they are used.

```{eval-rst}
.. autoclass:: looper.Tasks
   :members: task

.. autoclass:: looper.Task

.. autoclass:: looper.TaskSwitch
```

## PWM outputs

`simulation.pwms()` reads every PWM output of `contract.toml` with its state
now, `simulation.pwm(name)` one of them: `.duty` (0 to 1), `.frequency_hz`,
`.enabled` and the server's `.text`, such as `20.0 kHz · 37.5 % · center`.
Both raise `SimulationRefusedError` on a simulation without PWM outputs. The
checks of an output and of a pin's pulses are in the
[reference of expectations](expectations.md); they are free.

```{eval-rst}
.. autoclass:: looper.PwmOutputs
   :members: named

.. autoclass:: looper.PwmOutput

.. autoclass:: looper.PwmLeg
   :members:
   :undoc-members:
```

An output with `complementary = true` is a leg: `.complementary_pin`, `.deadtime_ns`
and `.leg`, a `PwmLeg` (None for any other output), with the server's `.leg_text`. A
change on the stream (`looper.PwmChange`, `page.pwm_changes`) carries `.leg` and
`.since_ns`, to the nanosecond.

## The board

`simulation.board()` reads the device as a block diagram, as looper-srv
describes it: the MCU, its ports (pins and analog channels), the buses with
the devices on them, the contract's sources, DMA channels and PWM outputs, the
wires between them and the notes about what the picture cannot show. Every
text and key is the server's. `board.port("ZC")` is a port by its name, with
what drives it in the applied signal graph (`.driven_by_text`,
`.driven_by_node_key`) and what reads it (`.read_by`, `.read_by_text`);
`board.bus("SPI1").tap("AS8510").text` is where a chip hangs, `CS 0`. The
board has a `revision` and a `revision_text` that says what changed since the
one before.

A pin that a chip registered in board code (blinky's MCP23008: `BTN_MCP`,
`LED_MCP`, `MCP_2` to `MCP_7`) names that chip's node in `.owner_key`, as
`parent_key` stays `mcu` for older windows; `.owner_key` is empty for the MCU's
own pins, and the MCU's subtitle counts those only. A chip wired by hand has its
lines as edges, like a `[[devices]]` device's, when the runtime reports them.

`simulation.board_state()` reads its live state: `state.pin("ZC")` and
`state.channel("POT")` a port's `.state_text` and `.value`,
`state.tap("device:SPI1:0")` a chip's `.exchanges` and `.unanswered`,
`state.rail("SPI1")` a bus's exchanges and its last one, `.last_us`. A state of
another `revision` than the board's means the board is to be read again.

Both are free. They also work in a project's code without a simulation
(`looper-srv inspect`) and at a debug probe, where the server describes the
device from the files alone: `board.source` is then `BoardSource.FILES`,
`board.source_text` says what that means, every part is unregistered and
`board_state()` has no live values.

What else a board carries:

- **Images.** `board.images` lists the images of a project with several;
  `simulation.board(image="boot")` marks every device that image does not
  compile (`node.outside_image`, `node.outside_image_text`). `node.images` says
  which images compile a device.
- **Where a part is declared.** `node.definition_place` is the file and line of
  its table in `looper.toml` or `contract.toml`
  (`DefinitionPlace(path, line)`). `board.unused_components` lists the
  components on `[components] paths` that no `[[devices]]` entry uses, each
  with a `[[devices]]` entry to copy (`toml_text`).
- **Parts of the signal graph.** A group of the graph flagged as a part is a
  node of kind `PART` (`board.parts`) with `part_origin == "graph"` and its
  `group_key`. Its ports name it, `board.port("POT").driven_by_text` is `Pot
  (part)`. `SignalGraph.add_part(starter, name, ports)` inserts a part starter
  (`looper-models` has five, see its README) the way the window does: all
  blocks in one group flagged as a part, the blocks at a port bound to `ports`
  in the starter's order.
- **The schematic.** With a `[schematic]` table in `looper.toml`, which the
  server reads in every session kind and without a licence,
  `board.schematic_text` names it (`blinky.kicad_sch · rev B`), a node has
  `part_ref` (`U3`) and `part_text` (`U3 · AS8510`), a port of the MCU its
  package pin in `pin_number` (`57`), and an IC that only the schematic has is a
  `PART` node with `part_origin == "schematic"` and its key
  `part:schematic:U4`, joined to the MCU's pins by edges of kind `NET` (their
  `net_name` says which net).

Where the server shows no board at all, both calls raise
`SimulationRefusedError` with the server's sentence.

## Faults at the inputs

`simulation.inputs` breaks an input of the firmware on purpose.
`set_fault(name, kind, *, value=None, until_restart=False)` takes a pin or an
analog channel by its name and holds it, whatever a signal graph, a signal or
a drive says, and `clear_fault(name)` takes the fault back:

```python
simulation.inputs.set_fault("POT", "SHORT_TO_GROUND")
simulation.inputs.set_fault("RTD_V", "OPEN", value=3.3)
simulation.inputs.set_fault("BUTTON", "STUCK", value=0)
simulation.inputs.clear_fault("POT")
```

| Kind | What the input reads |
| --- | --- |
| `STUCK` | `value`: a channel's in its unit, a pin's 0 (low) or 1 (high) |
| `SHORT_TO_GROUND` | 0 |
| `SHORT_TO_SUPPLY` | `value` |
| `OPEN` | `value`; a pin without one goes to its pull, where the simulation knows it |

A fault lasts until it is cleared, through a reset and a restart, or until the
next restart with `until_restart=True`. It belongs to the session and is never
written into a file. Setting or clearing one puts the signal graph in again:
what the graph remembers stays, but a unit delay and a state model begin their
steps anew. Faults at the inputs are free and need a looper-srv that reports the
capability `input_faults`.

```{eval-rst}
.. autoclass:: looper.Inputs
   :members:

.. autoclass:: looper.InputFaultKind
   :members:
   :undoc-members:
```

## Switch networks

`simulation.switching` reads and drives the switch networks that `looper.toml`
describes: relays, analog switches and the drivers and expanders in front of
them. `describe()` and `observe()` give the state, `network(name)` one network,
`path(from_net, to_net)` which elements join two nets now, `set_fault(network,
element, kind, *, contact=0, at_s=None, until_restart=False)` injects a fault
(`STUCK_CLOSED`, `STUCK_OPEN`, `CONTROL_DEAD`, `BOUNCING`) and `clear_fault`
takes it back, and `events(since)` yields the switching events and broken rules.
A fault belongs to the session and is never written into a file. The checks are in the
[reference of expectations](expectations.md); the
recipe [A switch matrix](../recipes/switch-matrix.md) uses them. Switch networks are free.

```{eval-rst}
.. autoclass:: looper.Switching
   :members:

.. autoclass:: looper.SwitchingState

.. autoclass:: looper.SwitchNetwork

.. autoclass:: looper.SwitchElement

.. autoclass:: looper.Contact

.. autoclass:: looper.NetGroup

.. autoclass:: looper.SwitchingPath

.. autoclass:: looper.SwitchingFinding

.. autoclass:: looper.SwitchingMark

.. autoclass:: looper.SwitchingFaultKind
   :members:
```

## Scenarios

A scenario is a file `scenarios/<name>.toml` of the project that says how a
simulation starts, what is measured and swept, and what is expected;
looper-srv runs it headless in an instance of the build of its own and writes a
report. `looper.scenario.run(file, ...)` runs one without a simulation of the
test's own; `simulation.scenario.run(file)` runs one beside a simulation, which
stays where it is. `simulation.scenario.list()` lists the files, and
`simulation.scenario.text(toml_text, as_pytest=True)` writes a scenario as a test. Both runs
return a `ScenarioResult`. A run that takes longer than `timeout_s` raises
`ScenarioTimeoutError`; a scenario that cannot run raises `SimulationRefusedError` with its
first finding and its line. Scenarios are free.

```python
import looper


def test_chopping_holds_the_error() -> None:
    result = looper.scenario.run("scenarios/tc-compensation.toml")
    assert result.passed, result.failures_text
    junit = result.report(looper.ReportFormat.JUNIT).content
```

`result.report(...)` takes a `ReportFormat` or its name (`"html"`, `"json"`, `"junit"`) and
returns a `ReportDocument`; its `content` holds the report's bytes.

```{eval-rst}
.. autofunction:: looper.scenario.run

.. autoclass:: looper.Scenarios
   :members:

.. autoclass:: looper.ScenarioResult
   :members:

.. autoclass:: looper.ScenarioRun

.. autoclass:: looper.ScenarioOutcome

.. autoclass:: looper.ScenarioEntry

.. autoclass:: looper.ScenarioFinding

.. autoclass:: looper.SweepPoint

.. autoclass:: looper.ReportFormat
   :members:

.. autoclass:: looper.ReportDocument

.. autoclass:: looper.ScenarioTimeoutError
```

## Registers of simulated chips

`simulation.registers()` reads the registers of the chips on a simulation's
buses (an I/O expander, an ADC), where the chip has a register description (an
SVD file). The microcontroller's own registers are not simulated; the server's
`not_simulated_text` says so. `read(path)` reads a register without side effects, `history(path,
since_s=, until_s=, writes_only=, most=)` lists who read and wrote it with the line of the firmware
and what a write caused, and `poke(path, value)` writes it as a bus transfer would, as
fault injection: the firmware is not told. A poke is undone by leaving its `with` block, by `undo()`
or by a restart. A path is `CHIP.REGISTER`, for example `MCP23008.OLAT`. This is free; on a board,
`registers()` stays read only and Pro.

```python
registers = simulation.registers()
with registers.poke("MCP23008.OLAT", 0x00):
    simulation.advance(0.01)
last_write = registers.history("MCP23008.OLAT", writes_only=True).accesses[0]
```

```{eval-rst}
.. autoclass:: looper.RegisterPoke
   :members:

.. autoclass:: looper.RegisterHistory

.. autoclass:: looper.RegisterAccess

.. autoclass:: looper.CausedStep
```

## The schematic checks (Pro)

`simulation.schematic_findings()` asks looper-srv to check the board's KiCad
schematic against the files (looper-srv `docs/schematic.md`): a pin that lies
elsewhere than `looper.toml` says, a part that is not in the schematic, a bus
without a pull-up. It answers with a `SchematicFindings` whose `header_text`
names the schematic, `pins_source_text` says whether the pins came from the
files alone or from the running board code too, and `findings` lists what was
found, each with the server's sentence, its check (`S3`), the part, pin and net,
the `node_key` of the board node it is about and its `definition_place`.
`findings.defects` are the findings that are no hints; `hints=True` adds the
hints, an IC that looper has no device for (check `S10`).

```python
with looper.run("looper-schematic-faults.toml", virtual=True) as simulation:
    findings = simulation.schematic_findings()
    for finding in findings.defects:
        print(finding.check, finding.text)
    # S1 MCP23008: U7 is not in the schematic blinky.kicad_sch; did you mean U2 (MCP23008-xSO)?
    # S3 converter: CS lies at PA4 in the schematic, looper.toml says PA3.
    # ...
```

Without a `[schematic]` table the list is empty and `empty_text` says how to
name a schematic. The checks are a looper Pro part: without a licence the call
raises `ProFeatureLockedError` with the server's sentence, while the free
display of the schematic on the board stays.

```{eval-rst}
.. autoclass:: looper.SchematicFindings

.. autoclass:: looper.SchematicFinding

.. autoclass:: looper.BoardSource
   :members:
   :undoc-members:

.. autoclass:: looper.DefinitionPlace

.. autoclass:: looper.UnusedComponent
```

```{eval-rst}
.. autoclass:: looper.Board
   :members: port, bus, node, of_kind, mcu, devices, ports, buses

.. autoclass:: looper.BoardNode

.. autoclass:: looper.BoardBus
   :members: tap

.. autoclass:: looper.BoardTap

.. autoclass:: looper.BoardEdge

.. autoclass:: looper.BoardNote

.. autoclass:: looper.BoardGraphRef

.. autoclass:: looper.BoardState
   :members: node, pin, channel, rail, tap

.. autoclass:: looper.BoardNodeState

.. autoclass:: looper.BoardTapState
```

## A bench (Pro)

A bench is two to eight devices on this PC whose CAN buses are joined, each
with a server of its own, on one clock: looper-srv builds each device as a
library and a bench host runs them in lockstep and plays the bus between them
(looper-srv `docs/bench.md`). `looper.run_bench("bench.toml")` starts
`looper-srv run --bench bench.toml` and attaches to every device's server:

```toml
[bench]
name = "lab"

[[members]]
name = "thermostat"                 # the first member leads
project = "thermostat/looper.toml"  # beside bench.toml

[[members]]
name = "gateway"
project = "gateway/looper.toml"

[[joins]]
bus = "CAN1"
members = { thermostat = "CAN1", gateway = "CAN1" }
```

```python
with looper.run_bench("bench.toml") as bench:
    gateway = bench.member("gateway")          # a Simulation, through its own server
    bench.advance(0.25)                        # the whole bench, on halted clocks
    status = gateway.bus_records("CAN1", sender="thermostat")
    assert status[0].acknowledged_by_text == "acknowledged by gateway"
    bench.hold()                               # returns once every device is halted
    print(bench.state().device("gateway").state_text)
```

Every device runs on a halted virtual clock. Run control from any device acts on
the whole bench; `bench.advance`, `bench.hold` and `bench.pace` go through the
leader, and `hold` and `pace` wait until every device followed.
`bench.state()` is the bench as the leader's server sees it: its devices --
each with its state, its time, where its server listens (`address`) and how
many windows are attached to that server (`windows`; decide by it, not by
`where_text`) -- the joined buses, and the other devices' resets as `marks`.
A reset on a bench is done when `reset` returns: `lives()` already lists the
next boot. The mark comes from the other server within a fraction of a
second, so a test reads it a moment later. Join and leave are told in
`revision_text`.

`simulation.bus_records(bus, sender=..., since=...)` reads the recorded frames
until the recording reached the clock, so a reading right after `advance`
sees the last frames too. On a bench a frame another device sent names it:
`sender_device` (what `sender="gateway"` matches; `sender="peer"` takes any
other device), `sender_text`, `acknowledged_by_text` and `refused_text`.
`RunStatus.halt` says why the simulation stands, as a `looper.Halt`: `kind`
as a lower-case word (`"breakpoint"`, `"time_limit"`, …), `text`, `short_text`,
`place` as `(path, line)` or `None`, and `at_us`. It is `None` while the
simulation runs, and from an older server. There is no breakpoint API in
Python: debugging is interactive, in the window's Source page.
`simulation.restart(..., counting=True)` rebuilds with line counts and restarts
(`False` rebuilds without; `None`, the default, keeps the running build's way).
`RunStatus` carries the bench's texts, `bench_text`, `peer_stop_text`,
`bench_chip_text` and `bench_chip_hover_text`; the board a `PEER` node.

`looper.run_bench(..., state="fresh")` starts every device from an erased flash,
or the factory state its definition names, and `state=Path("state")` keeps each
device's flash and OTP from run to run in a folder of its own
(`state/gateway/flash.bin`) -- the values and refusals of `looper.run`.

From two simulations that already run, `simulation.join_candidates("CAN1")`
lists the other servers on this PC, and `simulation.join_bus("CAN1",
candidate)` joins them: both servers build their devices as libraries and
restart into one host, this one leading; it returns once the bench formed.
`other.wait_for_bench()` waits for the other device, whose connection drops and
comes back as well. `simulation.leave_bench()` restarts every device alone.

A bench is Pro. Without a licence `run_bench` raises `BenchProLockedError`, a
`ServerStartError` and a `ProFeatureLockedError` at once, with the server's
sentence; the bench calls raise `ProFeatureLockedError`. A bench file that
does not fit, or a join the firmware has no bus for, raises `ServerStartError`
with the server's sentence; a join that did not go through raises
`SimulationRefusedError` with it.

```{eval-rst}
.. autofunction:: looper.run_bench

.. autoclass:: looper.Bench
   :members: member, member_names, leader, state, advance, advance_microseconds, hold, pace, close

.. autoclass:: looper.BenchState
   :members: device, device_names, this_device, leader

.. autoclass:: looper.BenchDevice

.. autoclass:: looper.BenchPhase

.. autoclass:: looper.JoinedBus

.. autoclass:: looper.BenchMark

.. autoclass:: looper.JoinCandidates
   :members: running

.. autoclass:: looper.JoinCandidate
   :members: preselected_bus

.. autoclass:: looper.JoinBusChoice
```

### UART joins, pin wires, more devices, the Bench page and loose mode

A bench joins more than CAN buses. The kind follows what you name.
`simulation.join_bus("UART2", gateway, "UART1")` wires this device's UART2 to
the gateway's UART1, TX to RX both ways (`uart_port=` names this device's
port when it is not 0; `join_candidates("UART2")` lists the other servers'
UARTs with their baud rates). A bench file does the same with `kind = "uart"`
in `[[joins]]`, and `[[wires]]` wires pins (see the example `bench.toml` of
looper-docs). `JoinedBus.kind` (a `looper.JoinKind`) and `.uart_port` say
which a join is; on a UART join `bus_records("UART2", sender="gateway")` reads
the bytes the other device sent.

`simulation.wire("HEAT_REQ", peer=gateway, peer_pin="IGN", delay_us=50)` wires
an output pin of this device to an input of another one with a declared delay
(2 µs or more; an edge made at t lands at t + delay). `wire_candidates(pin,
delay_us=...)` lists what fits, each pin with the reason when it does not, and
the price in `speed_text`. A wire's edges are recorded with
`PinChange.sender_device`; `Pin.drive_text` says that a wired input follows
another device.

A third device joins like the second: when the peer is already on a bench
(`candidate.bench_name`), `dashboard.join_bus("CAN1", peer=row,
peer_bus="CAN1")` adds the device to that bench, which restarts at 0 s with
the leader in the lead. A bench has at most eight devices, four joins and 16
wires. `Bench.members` and `Bench.member_names` follow the bench as it grows
and shrinks.

`simulation.bench_board()` is what the window's Bench page shows, as data: a
`BenchBoard` with one `BenchCard` per device (`card("gateway").state_text`),
the joins as `BenchRail`s with a `BenchTap` for every device on them, and the
pin wires as `BenchPinWire`s with their delay. `simulation.change_bench(wire="HEAT_IGN",
delay_us=80)` gives a wire another delay from the next barrier on, without a
restart, and keeps it in a bench file the window wrote (`.looper/bench/<bench>.toml`);
a bench file you wrote is not rewritten, and the wire's `hover_text` says so; `simulation.remove_from_bench("HEAT_IGN")` removes a join or wire and
restarts the bench at 0 s (the last one removed ends the bench).

A bench runs **exact** by default. `simulation.change_bench(mode="loose",
quantum_us=1000)` lets it step 1 ms at a time (50 µs to 100 ms): what should
land inside a step lands at its end, and says so: `Exchange.late_us`,
`PinChange.late_us` and `JoinedBus.late_text` (`40 frames late, at most 810 µs`).
`mode="exact"` goes back. `BenchState.mode`, `.quantum_us` and `.mode_text`
say which one runs, and `speed_text` and `traffic_text` say how fast and how
busy (empty while the bench is held or has run less than a second);
`BenchDevice.cost_text` is what each device costs. Everything above is Pro,
like the bench itself.

```{eval-rst}
.. autoclass:: looper.JoinKind

.. autoclass:: looper.BenchMode

.. autoclass:: looper.BenchBoard
   :members: card, rail

.. autoclass:: looper.BenchCard

.. autoclass:: looper.BenchCardPort

.. autoclass:: looper.BenchRail

.. autoclass:: looper.BenchTap

.. autoclass:: looper.BenchPinWire

.. autoclass:: looper.JoinPinChoice
```

## A real board (Pro)

`looper.attach_board` starts `looper-srv hardware` for a board at a debug probe
and returns a `Simulation` of it. Its watches are read and written through the
probe -- RAM only -- and three calls say more about the chip: `target()`,
`registers()` and `rtt()`, listed with `Simulation` above. They are part of looper Pro, except that `registers()` also answers in a
simulation, for its simulated chips (see [Registers of simulated chips](#registers-of-simulated-chips)); `target()` and `rtt()` raise
`SimulationRefusedError` there. The recipe
[Testing firmware on a board](../recipes/board.md) walks through them.
`RttChannelInfo` carries the server's own texts: `text`, `short_text` (the name
without the byte count) and `no_down_text` (why nothing can be written, empty if
it can), each an empty string by default.

```{eval-rst}
.. autofunction:: looper.attach_board

.. autoclass:: looper.Target

.. autoclass:: looper.BoardFault
   :members: bit

.. autoclass:: looper.FaultBit

.. autoclass:: looper.Registers
   :members:

.. autoclass:: looper.RegisterMap
   :members: register

.. autoclass:: looper.Peripheral

.. autoclass:: looper.PeripheralRegister

.. autoclass:: looper.RegisterField

.. autoclass:: looper.RegisterValue
   :members: field

.. autoclass:: looper.FieldValue

.. autoclass:: looper.RttChannel
   :members:

.. autoclass:: looper.RttBlock

.. autoclass:: looper.RttChannelInfo

.. autoclass:: looper.RttBytes
```

## Breakouts: a bus out to the host

A breakout opens a UART port, a CAN bus or an Ethernet bus of the simulation on the computer
the server runs on, so that a program there talks to the firmware as it talks
to a board: pyserial over `socket://`, python-can's socketcand interface,
PuTTY, SavvyCAN. looper opens a port and never creates one; what may be
opened, where it is reached and every sentence about it are looper-srv's.

```python
import can

breakout = simulation.open_breakout("CAN1", as_="socketcand")
bus = can.Bus(interface="socketcand", host="127.0.0.1", port=breakout.number, channel="can1")
simulation.advance(0.6)
status = bus.recv(timeout=1.0)          # 0x100, stamped with its simulated time
bus.send(can.Message(arbitration_id=0x101, data=[1, 1], is_extended_id=False))
simulation.advance(0.01)
simulation.bus_records("CAN1", sender="host")   # the frame, sender_text "host"
```

```python
import serial

breakout = simulation.open_breakout("UART1", as_="tcp", uart_port=1)
port = serial.serial_for_url(f"socket://127.0.0.1:{breakout.number}", timeout=0.2)
```

`open_breakout(bus, as_=..., port=..., uart_port=..., overflow=...)` takes
what `[[breakouts]]` of `looper.toml` takes: `as_` is `tcp`, `pty` (Linux,
macOS) or `com` (Windows, one end of a com0com pair) for a UART,
`socketcand` for CAN and `udp` for Ethernet; `port` is the TCP number of `tcp`
and `socketcand` (left out: any free one, socketcand 29536), the UDP port, the
pty's link or the COM port's name; `overflow` is `hold` (nothing is lost) or
`drop` (COM, pty and UDP only). The
breakout it returns says where the host reaches it -- `number`, `where_text`
`127.0.0.1:27000`, `instruction_text` -- and `notice_text` what was done. It
opens at the next boundary of the run: what the host sends enters at a loop
boundary, what the firmware sends leaves at its end, both in simulated time,
so a halted clock is advanced for anything to move.

`breakout_kinds(bus)` is what a bus can be broken out as here, each kind
available or not and why, with the COM ports of the computer.
`breakouts()` lists every breakout -- of `looper.toml`, of the board code and
of every client -- with its state and counts; `.on("UART1", uart_port=1)` is
one bus's. `change_breakout(breakout, port=..., overflow=..., peer=...)` opens one again
with other settings, `close_breakout(breakout)` closes it and returns the
server's notice. A breakout lasts until the server ends; a restart keeps it.

What a host program sent is an exchange with `from_host` set, `sender_text`
`host` and `host_text`, the Exchange tab's sentence; `bus_records(bus,
sender="host")` picks them. `run_state().breakouts` carries the header's
texts.

Every kind is free; a real COM port (no end of a pair) is Pro and raises
`ProFeatureLockedError` in the free download. A refusal -- a second breakout
on a port, a UART port the board code put a peer on, SPI or I2C, a project's
code without a simulation -- raises `SimulationRefusedError` with the
server's sentence.

```{eval-rst}
.. autoclass:: looper.Breakout

.. autoclass:: looper.Breakouts
   :members: on

.. autoclass:: looper.BreakoutKinds
   :members: kind

.. autoclass:: looper.BreakoutKindOption

.. autoclass:: looper.HostPort

.. autoclass:: looper.BreakoutKind

.. autoclass:: looper.BreakoutOverflow

.. autoclass:: looper.BreakoutOrigin

.. autoclass:: looper.RunBreakouts
```

### Ethernet over UDP

`open_breakout("ETH0", as_="udp")` opens an Ethernet bus on a UDP port of
127.0.0.1, `Breakout.number`. One datagram is one MAC frame of 14 to 1518 bytes,
from the destination address on and without the check sequence; anything else is
refused and counted in `Breakout.refused_in`. The firmware's frames go to `peer`,
`"127.0.0.1:47000"`, or without one to whoever wrote last.
`change_breakout(breakout, peer=...)` names another, and `peer=""` none. UDP
itself may lose a datagram that nobody counts, also under `hold`. It is free. The
recipe [Ethernet](../recipes/ethernet.md) has an example.

### SLCAN, SocketCAN and a breakout on a bench

CAN has more ways out than socketcand. `open_breakout("CAN1", as_="tcp",
protocol="slcan")` carries CAN as SLCAN (Lawicel ASCII) over TCP; `com` (a COM
pair, Windows) and `pty` (Linux, macOS) do the same. Point python-can at it with
`interface="slcan", channel=f"socket://127.0.0.1:{breakout.number}"`, or open it
in SavvyCAN or slcand; any bitrate the tool sets is answered, and the bus keeps
the firmware's rate. `Breakout.protocol` (`looper.BreakoutProtocol`) and
`.listen_only` (the tool opened the channel listen-only and sends nothing) say
what the host side speaks. SLCAN is free.

On Linux, `open_breakout("CAN1", as_="socketcan", port="vcan0")` puts the bus
on an existing SocketCAN interface that you made yourself (`sudo ip link add
vcan0 type vcan && sudo ip link set up vcan0`); `candump vcan0`, Wireshark and
python-can's `socketcan` see the simulation. looper never creates the
interface, and it is Linux only (`BreakoutKind.SOCKETCAN`). A virtual interface
is free; a real adapter such as `can0` is Pro (`breakout-real-port`) and raises
`ProFeatureLockedError` in the free download.

On a bench, a breakout on a joined CAN bus is one node more on the shared
wire: what the host sends reaches every device, and it receives every frame on
the wire. One breakout per joined bus. `Breakout.hosting_device` names the
device whose server holds it, `Breakout.via_text` says so in words, and
`JoinedBus.host_text` is the line in the joined bus. It needs a bench, so it is
Pro.

## Interrupts and DMA

`simulation.interrupts()` reads the interrupt sources and the lock,
`simulation.dma()` the DMA channels, `simulation.raise_interrupt(name, after_us)`
makes a source due, and `simulation.race(name)` is a `with` block that runs the
race mode (looper Pro). They return dataclasses (`Interrupts`, `InterruptSource`,
`InterruptLock`, `DmaChannels`, `DmaChannel`, `RaceCoverage`) whose fields the guide
[Interrupts and DMA from a test](../guides/interrupts-and-dma.md) lists. The checks
are in the [reference of expectations](expectations.md); every one is looper Pro.

```{eval-rst}
.. autoclass:: looper.Interrupts
   :members: source

.. autoclass:: looper.InterruptSource

.. autoclass:: looper.InterruptLock

.. autoclass:: looper.DmaChannels
   :members: channel

.. autoclass:: looper.DmaChannel

.. autoclass:: looper.RaceCoverage
   :members: complete
```

## The bootloader (Pro)

`simulation.images()`, `simulation.boot_chains()`, `simulation.power_cut()`,
`simulation.disarm_power_cut()` and `simulation.otp()` reach the bootloader's
parts; `flash.partition(name).write_image(...)` and `.header()` write an image
into a partition and read what it holds. The guide [The bootloader from a
test](../guides/bootloader.md) explains how they are used; the calls are looper
Pro, except for the partition names.

```{eval-rst}
.. autoclass:: looper.Image

.. autoclass:: looper.PartitionHeader

.. autoclass:: looper.BootChain
   :members:

.. autoclass:: looper.BootStep

.. autoclass:: looper.Otp
   :members:

.. autofunction:: looper.sweep_power_cuts
```

## Signal graphs

`simulation.apply_signal_graph(graph)` drives analog inputs and input pins from a
graph and `simulation.set_graph_value(node, value)` changes a value node of it;
`simulation.models()` and `simulation.model(name)` say which models the project
offers. `simulation.signal_graph()` reads the applied graph back -- its probes,
the pins it drives, its comparators, linked generators, selects, sample and
hold nodes, limits and slew rates, with a limit's `fault_text` -- and
`simulation.probe(name)` finds a probe's trace channel.
`simulation.read_table(path)` has the server read a CSV or PWL file for a Table
generator (`Signal.from_csv` does it in one step), and `simulation.starters()`
lists the graphs to begin with. `simulation.switch_groups(groups, blocks)`,
`switch_group(key, on)` and `switch_block(key, on)` switch groups and blocks of
the applied graph in one step, `simulation.graph_switches(since)` walks the
switches the stream recorded, and `simulation.chain_groups()` and
`chain_group(key)` read the groups. See [Setting the scene](../guides/scene.md#a-graph-of-signals),
[Comparators and input pins](../guides/scene.md#comparators-and-input-pins),
[Generators that move and signal logic](../guides/scene.md#generators-that-move-and-signal-logic) and
[Groups, labels and sums](../guides/scene.md#groups-labels-and-sums).

```{eval-rst}
.. autoclass:: looper.SignalGraph
   :members: generator, channel, pin, watch, pwm_leg, value, operation, sum, compare, select, sample_hold, unit_delay, sample, limit, slew_rate, model, label, set_signal, read_signal, switched_off, title, drive, drive_pin, probe, add_part

.. autoclass:: looper.SignalNodeKind
   :members:
   :undoc-members:

.. autoclass:: looper.NodeOutput

.. autoclass:: looper.CompareSettings

.. autoclass:: looper.SampleMode
   :members:
   :undoc-members:

.. autoclass:: looper.SampleSettings

.. autoclass:: looper.LimitSettings

.. autoclass:: looper.SlewSettings

.. autoclass:: looper.SignalGraphState
   :members: pin_target, node, node_state, label, value

.. autoclass:: looper.SignalLabel

.. autoclass:: looper.LabelState

.. autoclass:: looper.BlockState
   :members: is_live

.. autoclass:: looper.BlockLiveness
   :members:
   :undoc-members:

.. autoclass:: looper.GraphCapacity

.. autoclass:: looper.GraphValueState

.. autoclass:: looper.ChainGroupState

.. autoclass:: looper.GraphSwitchMark

.. autoclass:: looper.GraphProbe

.. autoclass:: looper.PinTargetState

.. autoclass:: looper.GraphNodeState

.. autoclass:: looper.TableFile
   :members: signal

.. autoclass:: looper.Starters
   :members: names, named

.. autoclass:: looper.Starter

.. autoclass:: looper.StarterNeeds

.. autoclass:: looper.SignalModel
   :members: output

.. autoclass:: looper.ModelParameter
```

### Feedback, phase, sampling on an event, open-drain, edge outputs

`SignalGraph.unit_delay(key, reads, step_us=0, initial=0.0, group="")` is
the memory that lets a graph close a loop: it gives what it took one step ago
(`y[k] = x[k-1]`; `UnitDelaySettings`; `step_us=0` is Auto, the smallest step of a
stepped model in the loop, else 100 µs). A loop without one is refused. A
counter: `.unit_delay("z", "sum").value("one", 1.0).operation("sum", ADD, "z", "one")`.
`GraphNodeState.resolution_text` says which step it took.

`generator(..., phase="phi")` takes the phase in degrees from another node (a
sine, square, triangle, sawtooth, pulse or rectified sine); "phase" is in
`LINKABLE_FIELDS`. A jump of `phi` moves the wave at that microsecond; the
frequency never changes by it.

`sample_hold(key, reads, trigger=None, mode=SampleMode.EVENT)` is sampled by a chain
action instead of an edge: `.sample("take", "h")` (`SampleAction`) samples it at
the moment of the chain's event. The trigger is required except on `EVENT`
(a `ValueError` both ways). `GraphNodeState.sampled_by_text` names the chains.

`drive_pin(pin_id, node, open_drain=True, pull=PinPull.UP)` makes the graph one
more driver on a wired-AND line: it pulls the pin low below 0.5 and lets go from
0.5 up. `PinPull` is `FIRMWARE`, `UP` or `DOWN` (the board's pull when the
firmware names none). `Pin.open_drain`, `.pull_text`, `.drivers_text` and
`.floating` say how the line stands, and `sim.drive_pin(pin, False)` pulls an
open-drain line, `True` lets go.

A model of your own may name outputs that switch within a step
(`edges = ("zero_cross",)`, see looper-docs "Write a model"); `list_models()`
gives them as `SignalModel.edge_outputs` and `.edges_text`. A comparator or a
pin target behind one gets its edge to the microsecond.

```{eval-rst}
.. autoclass:: looper.UnitDelaySettings

.. autoclass:: looper.SampleAction

.. autoclass:: looper.PinPull
```

### Chains

The event half of a graph: conditions, logic and actions that run inside the
simulation. The guide [Chains from a test](../guides/chains.md) explains them;
`simulation.chains()`, `simulation.chain_groups()`, `simulation.switch_chain(group, on)`,
`simulation.run_until_chain(name, timeout_s)` and
`simulation.export_chain(group, run_for_s)` read, switch, run and export them;
`simulation.read_dbc(path)` reads a DBC file's messages for the fields of a
message.

```{eval-rst}
.. autoclass:: looper.SignalGraph
   :members: when, threshold, delay, counter, once, any_of, all_of, gate, logic, sequence, switch_signal, switch_group, inject_fault, raise_interrupt, reset_firmware, send, reply, set_pin, mark, hold, link, group
   :noindex:

.. autoclass:: looper.DbcFile
   :members: message

.. autoclass:: looper.DbcMessage

.. autoclass:: looper.DbcSignal

.. autoclass:: looper.BusReceived

.. autoclass:: looper.BusTimeout

.. autoclass:: looper.Crossing
   :members:
   :undoc-members:

.. autoclass:: looper.Clock

.. autoclass:: looper.Start

.. autoclass:: looper.Interrupt

.. autoclass:: looper.ResetSeen

.. autoclass:: looper.Threshold

.. autoclass:: looper.Delay

.. autoclass:: looper.WhileWaiting
   :members:
   :undoc-members:

.. autoclass:: looper.Counter

.. autoclass:: looper.Logic

.. autoclass:: looper.Sequence

.. autoclass:: looper.Step

.. autoclass:: looper.StepKind
   :members:
   :undoc-members:

.. autoclass:: looper.BusSend

.. autoclass:: looper.BusReply

.. autoclass:: looper.Field

.. autoclass:: looper.SetPin

.. autoclass:: looper.PinDo
   :members:
   :undoc-members:

.. autoclass:: looper.Mark

.. autoclass:: looper.Hold

.. autoclass:: looper.SwitchSignal

.. autoclass:: looper.SignalDo
   :members:
   :undoc-members:

.. autoclass:: looper.SwitchGroup

.. autoclass:: looper.GroupDo
   :members:
   :undoc-members:

.. autoclass:: looper.Fault

.. autoclass:: looper.FaultKind
   :members:
   :undoc-members:

.. autoclass:: looper.ChainGroup

.. autoclass:: looper.ChainBlockState

.. autoclass:: looper.ChainRun

.. autoclass:: looper.SequenceState
   :members:

.. autoclass:: looper.SequenceProgress
   :members:
   :undoc-members:

.. autofunction:: looper.step_port
```

## Triggers

`simulation.triggers` is a `Triggers`; the guide [Triggers](../guides/triggers.md)
explains how they are used.

```{eval-rst}
.. autoclass:: looper.Triggers
   :members:

.. autoclass:: looper.Trigger
   :members: has_fired, is_live

.. autoclass:: looper.TriggerMode
   :members:
   :undoc-members:

.. autoclass:: looper.TriggerState
   :members:
   :undoc-members:

.. autoclass:: looper.Edge

.. autoclass:: looper.Pattern

.. autoclass:: looper.PinLevel

.. autoclass:: looper.EdgeWhile

.. autoclass:: looper.Width

.. autoclass:: looper.Quiet

.. autoclass:: looper.Value

.. autoclass:: looper.ExchangeCondition

.. autoclass:: looper.AnalogCondition

.. autoclass:: looper.SequenceCondition

.. autoclass:: looper.LegPattern

.. autoclass:: looper.LegLevel

.. autoclass:: looper.Polarity
   :members:
   :undoc-members:

.. autoclass:: looper.Comparison
   :members:
   :undoc-members:
```

## Decoding

Pure functions that take the bytes of a frame or a datagram apart, without a
simulation.

```{eval-rst}
.. automodule:: looper.decoding.tecmp
   :members:

.. automodule:: looper.decoding.xcp
   :members:
```

## Strategies for property tests

Needs the optional dependency `hypothesis` (`looper-py[hypothesis]`).

```{eval-rst}
.. automodule:: looper.strategies
   :members: unsigned, signed, one_of_values, raw, fields, length_prefixed, with_checksum, sum8, xor8, bus_messages
```

## Errors

```{eval-rst}
.. autoexception:: looper.SimulationRefusedError

.. autoexception:: looper.RebuildFailedError

.. autoexception:: looper.ProFeatureLockedError

.. autoexception:: looper.SimulationUnreachableError

.. autoexception:: looper.ServerStartError

.. autoexception:: looper.BenchProLockedError

.. autoexception:: looper.ContractMismatchError
```
