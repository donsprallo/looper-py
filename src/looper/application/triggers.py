"""What a test does with the simulation's triggers.

Arm a condition, let time pass, then ask when and how often it fired. The
simulation fires at the exact simulated instant, so a test reads the fire
time rather than catching the moment itself. A SINGLE trigger holds the
simulation `post_us` after it fires: on a halted clock, `advance` returns
there, early, and the window shows the same moment.

Triggers outlive the connection and are shared with every client: what a
test arms on a simulation it shares with a window, it disarms again --
`disarm_own` does that for everything this test armed.
"""

from __future__ import annotations

import os
from collections.abc import Mapping

from looper.application.content_triggers import analog_condition, exchange_condition
from looper.application.ports import Inspector, SimulationRefusedError
from looper.domain.model import Trigger, TriggerCondition, TriggerMode, TriggerRequest
from looper.domain.model.content_conditions import AnalogCondition, ExchangeCondition
from looper.domain.model.leg_conditions import LegLevel, LegPattern
from looper.domain.model.pwm_legs import PwmLeg


def client_name() -> str:
    """What this process calls itself to other clients: display only, never an authorisation."""
    return f"looper-py {os.getpid()}"


class Triggers:
    """The triggers of one simulation, as a test arms and reads them."""

    def __init__(self, inspector: Inspector) -> None:
        self._inspector = inspector
        self._name = client_name()

    def arm(
        self,
        condition: TriggerCondition,
        *,
        mode: TriggerMode = TriggerMode.SINGLE,
        label: str = "",
        pre_us: int = 0,
        post_us: int = 0,
    ) -> Trigger:
        """Have the simulation watch for `condition` from now on.

        Raises:
            SimulationRefusedError: If the simulation cannot watch for it;
                the message says what it can.
        """
        request = TriggerRequest(condition, mode=mode, label=label, pre_us=pre_us, post_us=post_us)
        return self._inspector.arm_trigger(request, self._name)

    def exchange(
        self,
        bus: str,
        *,
        direction: str = "either",
        contains: bytes | None = None,
        starts_with: bytes | None = None,
        address: int | None = None,
        in_response: bool = False,
    ) -> ExchangeCondition:
        """A condition on the content of an exchange, to `arm`, by the bus's name.

        ``triggers.arm(triggers.exchange("UART1", direction="rx", contains=b"OK"))``
        fires when the firmware receives bytes with ``OK`` anywhere in
        them; `starts_with` looks at their start only. `direction` is
        ``rx``, ``tx`` or ``either``; `address` narrows it to one identifier
        or I2C/SPI address; `in_response` looks at the answer of a read
        instead. Needs a server that arms content triggers.

        Raises:
            ValueError: If both patterns are given, or the direction is unknown.
            SimulationRefusedError: If the firmware registered no such bus.
        """
        return exchange_condition(
            self._inspector,
            bus,
            direction=direction,
            contains=contains,
            starts_with=starts_with,
            address=address,
            in_response=in_response,
        )

    def analog(
        self,
        channel: str,
        *,
        rises_above: float | None = None,
        falls_below: float | None = None,
        crosses: float | None = None,
        hysteresis: float = 0.0,
    ) -> AnalogCondition:
        """A condition on an analog channel's level, to `arm`, by the channel's name.

        ``triggers.arm(triggers.analog("ADC_CH1", rises_above=1.0, hysteresis=0.05))``
        fires when the value rises above 1.0 in the channel's unit, and
        again only after it fell below 0.95. Give exactly one of
        `rises_above`, `falls_below` and `crosses`. Needs a server that arms
        content triggers.

        Raises:
            ValueError: If not exactly one level is given.
            SimulationRefusedError: If the firmware registered no such channel.
        """
        return analog_condition(
            self._inspector,
            channel,
            rises_above=rises_above,
            falls_below=falls_below,
            crosses=crosses,
            hysteresis=hysteresis,
        )

    def legs(self, states: Mapping[str, PwmLeg | str]) -> LegPattern:
        """A condition on PWM legs that stand in these states together, to `arm`.

        ``triggers.arm(triggers.legs({"W": PwmLeg.OFF}))`` halts where W is
        left floating. A step of a commutation names every phase:
        ``triggers.legs(dict(zip("UVW", SIX_STEP_FORWARD[0])))``. It fires
        when the states are entered, not for those the legs stand in when it
        is armed. The names are those of contract.toml; needs a server with
        the capability ``pwm_leg_triggers``.

        Raises:
            ValueError: For a word that is no state of a leg.
        """
        return LegPattern(tuple(LegLevel(name, PwmLeg(state)) for name, state in states.items()))

    def disarm(self, trigger: Trigger | int) -> Trigger:
        """Stop a trigger, whichever client armed it, and say where it stood.

        Raises:
            SimulationRefusedError: If no such trigger was armed.
        """
        return self._inspector.disarm_trigger(_id_of(trigger), self._name)

    def disarm_own(self) -> tuple[Trigger, ...]:
        """Stop every trigger this process armed that still watches or holds."""
        return tuple(
            self.disarm(trigger) for trigger in self.all() if self._is_own_and_live(trigger)
        )

    def current(self, trigger: Trigger | int) -> Trigger:
        """A trigger as the simulation holds it now: its fires, its state.

        Raises:
            SimulationRefusedError: If the simulation holds no such trigger.
        """
        trigger_id = _id_of(trigger)
        for held in self.all():
            if held.trigger_id == trigger_id:
                return held
        raise SimulationRefusedError(f"the simulation holds no trigger {trigger_id}")

    def all(self) -> tuple[Trigger, ...]:
        """Every trigger the simulation holds, armed or not, from every client."""
        return self._inspector.read_triggers()

    def live(self) -> tuple[Trigger, ...]:
        """The triggers that still watch, or hold the place they fired at."""
        return tuple(trigger for trigger in self.all() if trigger.is_live)

    def _is_own_and_live(self, trigger: Trigger) -> bool:
        return trigger.armed_by == self._name and trigger.is_live


def _id_of(trigger: Trigger | int) -> int:
    return trigger if isinstance(trigger, int) else trigger.trigger_id
