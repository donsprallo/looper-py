# Triggers

Sometimes the question is not "what happened in this window" but "what
happens *after* the LED changes" or "how often does this pin fall". A
trigger is a condition you hand to the simulation. The simulation watches for
it and fires at the exact simulated instant it became true -- your test does
not have to catch the moment, it only reads afterwards when and how often it
happened.

```python
led = simulation.pin("LED_STATUS")
trigger = simulation.triggers.arm(looper.Edge(led.pin_id), post_us=1_000)
try:
    simulation.advance(2.0)
    fired = simulation.triggers.current(trigger)
finally:
    simulation.triggers.disarm_own()

print(fired.state, fired.fires, fired.last_fired_at_us)
```

```text
TriggerState.HELD 1 <the simulated microsecond the LED changed at>
```

## The three steps

1. **Arm.** `simulation.triggers.arm(condition, ...)` returns a `Trigger`
   holding the number the simulation gave it.
2. **Let time pass.** `simulation.advance(seconds)` on a halted clock. The
   simulation watches while the firmware runs.
3. **Read.** `simulation.triggers.current(trigger)` gives the trigger as the
   simulation holds it *now*: `fires`, `last_fired_at_us`, `state`. What
   `arm` returned is how the trigger stood when it was armed; it does not
   update itself, so read `current` after the time has passed.

Times in a trigger are **simulated microseconds** and end in `_us`, the same
unit as in the event stream. `advance` takes seconds.

## Single and normal

`mode` says what a trigger does when it fires.

`TriggerMode.SINGLE` (the default)
: Fires once, then **halts the simulation** `post_us` later -- for every
  client. A looper-gui window attached to the same simulation stops at the
  same instant. With `post_us=0` the halt is at the fire itself.

`TriggerMode.NORMAL`
: Counts every fire and never halts. The simulation runs on; you read
  `fires` at the end.

```{figure} ../images/trigger-hold.svg
:alt: A timeline. The simulation runs until the trigger fires, goes on for post_us, and is then halted; advance returns at that halt point, before the two seconds it was asked for.

A SINGLE trigger fires, goes on for `post_us`, and halts the simulation.
`advance` returns at the halt point, early.
```

On a halted clock, `advance` returns early at the halt point. So after a
SINGLE trigger fired, ask the simulation where it is rather than assuming the
whole span passed:

```python
held_at_us = round(simulation.simulated_seconds * 1_000_000)
assert held_at_us == fired.last_fired_at_us + 1_000       # fire time + post_us
```

The halt stops that one run, not the simulation for good: the next
`advance` runs its whole span. The trigger stays `HELD` and does not fire
again until it is disarmed and armed anew.

`trigger.state` tells where a trigger stands: `ARMED` while it watches,
`FIRED` and `HELD` once a SINGLE trigger has fired and the simulation halts
at `hold_at_us`, `DISARMED` after it was stopped, and `REFUSED` if the
simulation turned it down. A NORMAL trigger stays `ARMED` however often it
fires; its `fires` count is what changes. `has_fired` is true from the first
fire, and `is_live` while the trigger still watches or has halted the simulation.

## Conditions

A condition says what to watch for. Pins are named by `pin_id`, watched
variables by `channel_id`:

```python
led = simulation.pin("LED_STATUS").pin_id
button = simulation.pin("BUTTON_MODE").pin_id
counter = simulation.watch_variable(variable.variable_id).channel_id
```

| Condition | Fires when |
| --- | --- |
| `looper.Edge(pin_id, polarity)` | the pin changes level; `polarity` is `Polarity.RISE`, `FALL` or `ANY` (the default) |
| `looper.Pattern((PinLevel(pin_id, high=True), ...))` | every pin named stands at its level -- at the moment this *becomes* true |
| `looper.EdgeWhile(edge, levels)` | the edge happens while the other pins stand at their `levels` |
| `looper.Width(pin_id, high, comparison, duration_us)` | a high (or low) pulse whose length compares as asked is seen; see below |
| `looper.Quiet(pin_id, duration_us)` | the pin does not change for `duration_us` |
| `looper.Value(channel_id, comparison, value, mask, on_change)` | a watched variable compares as asked, or changes at all |
| `looper.BusReceived(bus_id, address, ...)` | a message crosses a bus; see [Chains](chains.md#the-builders) |
| `looper.BusTimeout(bus_id, address, duration_us, ...)` | no such message came for `duration_us` |
| `looper.Clock(period_us, phase_us)` | at the phase, then every period |
| `looper.Start(first_life_only)` | at 0 s and after every reset |
| `looper.Interrupt(source_id, on_entry)` | a source becomes pending, or its handler is entered |
| `looper.ResetSeen(cause)` | a boot begins after a reset of that cause |
| `simulation.triggers.exchange(bus, ...)` | what crossed a bus has the bytes asked for; see [What crossed a bus](#what-crossed-a-bus) |
| `simulation.triggers.analog(channel, ...)` | an analog channel rises above, falls below or crosses a level; see [An analog level](#an-analog-level) |
| `simulation.triggers.legs({name: state, ...})` | half bridges enter these states together; see [The states of PWM legs](#the-states-of-pwm-legs) |
| `looper.SequenceCondition(first, second, within_us, second_absent)` | `second` follows `first` within `within_us` (0: no limit), or with `second_absent=True` the window passes without it; looper-srv's pytest export writes it for a Logic trigger of two steps |

The six rows from `BusReceived` to `ResetSeen` are the conditions of [chains](chains.md) too -- a trigger is a
chain of one condition and, for a SINGLE trigger, a halt -- so what they
mean is told there.

A few examples:

```python
# the LED rises while the mode button is held down (it is active low)
looper.EdgeWhile(
    looper.Edge(led, looper.Polarity.RISE),
    (looper.PinLevel(button, high=False),),
)

# a high pulse on the LED that lasts longer than 600 microseconds
looper.Width(led, high=True, comparison=looper.Comparison.GT, duration_us=600)

# the button pin does not change for five milliseconds
looper.Quiet(button, duration_us=5_000)

# the low four bits of a watched variable are at least 3
looper.Value(counter, looper.Comparison.GE, value=3, mask=0xF)

# the variable changes, whatever it changes to
looper.Value(counter, on_change=True)
```

### When exactly a condition fires

- **Width.** `GT` and `GE` fire **the moment the length is exceeded**, in the
  middle of the pulse. `EQ`, `NE`, `LT` and `LE` can only be decided when the
  pulse ends, so they fire at the **closing edge**.
- **Pattern** fires when the pattern becomes true, not on every loop it stays
  true.
- **Value** is compared where the simulation reads the watch, **at most once
  per loop**. A variable that goes to 3 and back between two reads is not
  seen. `mask=0` means all bits.

### What crossed a bus

`simulation.triggers.exchange(bus, ...)` builds the condition from the bus's
name, as the firmware registered it. Arm it like any other:

```python
triggers = simulation.triggers

ok = triggers.exchange("UART1", direction="rx", contains=b"OK")
fired = triggers.arm(ok, mode=looper.TriggerMode.NORMAL)
```

| Argument | Means |
| --- | --- |
| `direction` | `"rx"` (the firmware receives), `"tx"` (it sends) or `"either"`, the default |
| `contains=` | these bytes **anywhere** in the exchange |
| `starts_with=` | these bytes at its **start**; not together with `contains=` |
| `address=` | one CAN identifier, or one I2C or SPI address; without it, every address |
| `in_response=True` | look at the answer, such as the data an I2C read returned, not at what was written |

`triggers.exchange("I2C1", address=0x20, in_response=True, starts_with=b"\x42")`
fires when a read of register data from address `0x20` begins with `42`.
A trigger sees what crossed the bus, not who sent it; there is no `from=`.
The simulation refuses a pattern of more than 64 bytes with *A trigger looks
at the bytes of one exchange; a pattern longer than 64 bytes never matches.*

The condition is `looper.ExchangeCondition`, in the positional order that
looper-srv's pytest export writes (`bus_id, query, direction, address,
address_mask, extended, pattern, pattern_mask, anywhere, in_response`). It is
named apart from `looper.Exchange`, an exchange the stream recorded, which
keeps its name.

### An analog level

```python
level = triggers.analog("ADC_CH1", rises_above=1.0, hysteresis=0.05)
```

Give exactly one of `rises_above=`, `falls_below=` and `crosses=`, the level in
the channel's unit. With a `hysteresis`, the trigger fires again only after the
value has gone back past the level by that much: here it fires when the value
rises above 1.0, and again only after it fell below 0.95. A negative hysteresis
is refused (*A hysteresis below 0 is no hysteresis; give 0 or more.*), and so
is a channel that is not analog (*Channel 9 is not an analog channel of this
simulation.*) and a looper-rt without analog triggers (*Analog triggers need a
newer looper-rt; update looper-rt and rebuild.*). The simulation describes it:
`ADC_CH1 rises above 1 V (hysteresis 0.05 V) – looked at whenever the firmware
reads it`.

The words at the end are the limit. The simulation looks at an analog channel
**only when the firmware reads an input or writes an output**, not between two
reads. A level crossed and left again between two reads is not seen, and the
first value it sees only says where the channel stands. For the exact
microsecond of a crossing, use a *Threshold* of the [signal graph](scene.md).

Both conditions need a server with the capability `content_triggers`, and a
server without it refuses them.

### The states of PWM legs

A PWM output with `complementary = true` in `contract.toml` is a leg, a half
bridge that stands in one of the five states of `looper.PwmLeg` (see
[PWM legs and commutation](expectations.md#pwm-legs-and-commutation)).
`triggers.legs(...)` builds the condition from the outputs' names in the
contract:

```python
from looper import SIX_STEP_FORWARD, PwmLeg

# phase W is left floating
triggers.arm(triggers.legs({"W": PwmLeg.OFF}), post_us=1_000)

# the first step of the table, on all three phases at once: once per electrical turn
step = dict(zip("UVW", SIX_STEP_FORWARD[0]))
triggers.arm(triggers.legs(step), mode=looper.TriggerMode.NORMAL)
```

- It fires when the legs **enter** the states, at the instant of the change that
  made it so. If they stand there already when it is armed, it waits until they
  have left and come back. A new duty in the same state enters nothing.
- Phases that change at the same instant are one change. What holds only between two of
  them, while one phase is set after the other, never fires.
- A **stopped** output stands in no state here, not even in `OFF`, so a stop of
  the bridge does not fire. The checks `takes_legs` and `follows` count it as `OFF`.

The condition itself is `looper.LegPattern`, a tuple of
`looper.LegLevel(name, state, negated)`. With `negated=True` the leg stands in any
state but that one:

```python
leaves = looper.LegPattern((looper.LegLevel("W", PwmLeg.OFF, negated=True),))
low = triggers.legs({"W": PwmLeg.LOW})
looper.SequenceCondition(triggers.legs({"W": PwmLeg.OFF}), low, within_us=2_000, second_absent=True)
```

The simulation refuses an output that is no leg (*FAN is no PWM leg: it is on or
off and has a duty.*) and an older looper-rt (*Triggers on a leg's state need a
newer looper-rt; update looper-rt and rebuild.*). It is a trigger's condition: a
[chain](chains.md) does not take it, and its block says so in `chains()`. Whether the
server and the firmware's looper-rt have it says `"pwm_leg_triggers" in
simulation.description.capabilities`.

## Label, before and after

`label` is text other clients are shown next to the trigger; the simulation
describes the condition itself as well, in `trigger.description` (for
example `BUTTON falls`). `pre_us` and `post_us` are for a window: how much
before a fire it shows, and how much after. `post_us` is also, for a SINGLE
trigger, how long the simulation goes on before it halts.

## Clean up after yourself

Triggers are **shared** between all clients and **outlive the connection**.
What a test arms stays armed when the test ends. On a simulation of your own
that does not matter; on one a window is also looking at, a left-over SINGLE
trigger would halt the window's simulation. So disarm in a `finally`:

```python
try:
    ...
finally:
    simulation.triggers.disarm_own()
```

`disarm_own()` stops every live trigger this process armed and returns where
each stood. `disarm(trigger)` stops one, by object or by number, whichever
client armed it. To look around: `triggers.all()` lists every trigger the
simulation holds, from every client; `triggers.live()` only those still
watching or holding.

Other clients see your tests under the name `looper-py` and the process
number. It is for display only; it does not authorise anything.

## What the simulation refuses

Not everything can be watched as a trigger. A pin or channel the simulation does not have is refused, and so is
any content condition on a looper-rt that cannot look at content. The refusal is a
`looper.SimulationRefusedError` with the simulation's own sentence, which says
what it can do instead. `current` and `disarm` raise it as well for a trigger
number the simulation does not hold.

For a trigger in a whole test, see the recipe
[What does the firmware do right after an event?](../recipes/trigger-reaction.md).
