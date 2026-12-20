# Does the matrix switch what it should, and does it find a welded relay?

**The question.** A relay matrix joins a row to a column. Does the firmware
route break before make, never put two instruments on one row, stay within the
control supply, and notice a contact that has welded shut?

**Why it is worth a test.** A welded contact exists on a bench only after a
relay has failed. In the simulation you weld one on purpose, before the board
is built.

## How

The project describes its switch network in `looper.toml`
(`[[switch_networks]]`; looper-docs, "Switch networks"). The test welds a relay,
lets the firmware run and checks what the network did. The example is
`examples/switch_matrix` of looper-docs: an 8 x 4 matrix of relays K(r, c) on
two MCP23017 and four ULN2803, with a self-test at power-on.

```python
import looper


def test_the_self_test_finds_a_welded_relay() -> None:
    with looper.run("examples/switch_matrix/looper.toml", virtual=True) as simulation:
        simulation.switching.set_fault("SW1", "K12", "STUCK_CLOSED")
        simulation.advance(0.015)

        check = simulation.expect()
        check.path("IN3", "OUT4").connected()      # the weld
        check.path("IN3", "OUT2").never_connected()  # nothing was switched
        check.path("OUT2", "OUT4").never_connected()
        report = check.evaluate(for_seconds=0.01)
        assert report, report.summary

        first_welded = next(one for one in simulation.variables() if one.path == "selftest.first_welded")
        watch = simulation.watch_variable(first_welded.variable_id)
        simulation.advance(0.01)
        assert simulation.watches()[0].value == 12
```

A healthy board is the same test without the fault: the self-test passes, a
route written into `route.row` and `route.column` closes K10, and
`check.break_before_make("OUT*", 0.0005)` and
`check.switching("SW1").within_budget()` hold.

## Which fault, and where it shows

| Fault | Call | Shows as |
| --- | --- | --- |
| a welded contact | `set_fault("SW1", "K12", "STUCK_CLOSED")` | the path IN3 to OUT4 is joined whatever the control says |
| a relay that never closes | `... "STUCK_OPEN"` | `path(...).connected()` fails |
| a dead coil or driver channel | `... "CONTROL_DEAD"` | the element ignores its control |
| a bouncing contact | `... "BOUNCING"` | rules with a gap (`break_before_make`) are tested against the bounce |

`at_s=` starts the fault at a simulated time, `until_restart=True` ends it with
the next restart, and `clear_fault` takes it back.

## As a scenario

The same question as a file runs headless and writes a report;
`looper.scenario.run("examples/switch_matrix/scenarios/welded-relay.toml")`
runs it from a test.
