# The tasks of an RTOS

A firmware on FreeRTOS runs in looper with its own tasks, and looper records
every switch between them. A test reads both, on a halted clock with the same
numbers every time. Both calls are free. For the example itself and how a
FreeRTOS project is set up, see the guide on FreeRTOS in {learn}`looper-docs
<index.html>`.

## `simulation.tasks()`

```python
simulation.advance(0.1)
producer = simulation.tasks().task("producer")

assert producer.priority == 1
assert producer.entry == "producer"
assert producer.switched_in > 0
```

`task(name)` raises `KeyError` for a name that is no task, and the message lists
the tasks there are. A firmware without an RTOS has none: `tasks` is empty and
`state_text` says why.

| `Task` | Meaning |
| --- | --- |
| `name`, `context_id` | the name the firmware gave it, and its number in a `TaskSwitch` |
| `state` | `running`, `ready`, `blocked`, … |
| `priority`, `priority_text` | its priority in the RTOS, a larger number is more urgent in FreeRTOS |
| `entry`, `path`, `line` | the function it runs and where that is; empty when the debug information does not name it |
| `stack_words`, `stack_text` | the stack the firmware gave it, in the RTOS's words |
| `switched_in`, `run_text` | how often the scheduler switched to it |
| `host_deepest_bytes`, `host_stack_bytes`, `host_stack_text` | the most its stack held on this computer, and what it has there |

The host's bytes are those of this computer's compiler: compare them between two
runs or two tasks, and do not size the target's stack from them.

## `simulation.task_switches()`

```python
begin = simulation.run_state().now_us
with simulation.race("BUTTON"):  # looper Pro
    simulation.advance(0.1)

reasons = {switch.reason for switch in simulation.task_switches(since_us=begin)}
assert "race" in reasons
```

Each `TaskSwitch` has `sim_us`, `from_name`, `to_name` and the `reason`:

| `reason` | Why the scheduler switched |
| --- | --- |
| `start` | it started, into the first task |
| `block` | the task waits: a delay, a queue, a semaphore |
| `yield` | the task gave way and stays ready |
| `tick` | the tick made another task due |
| `isr` | an interrupt made another task due |
| `race` | the race mode forced it (`simulation.race()` is looper Pro) |

The call waits until the recording has caught up with the clock, so it can
follow `advance` directly.
