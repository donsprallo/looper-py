"""What a test can expect of a PWM output, of the pulses on a pin and of its lines (free).

Each subject has the window read what it is about: a PWM output's state at
the window's start and the server's measurement of it, or the server's
measurement of a pin's edges. A server without PWM outputs, or one that
does not measure pins, refuses the evaluation with a sentence that says so.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from looper.application.arguments import finite_seconds
from looper.application.interrupt_subjects import UNITS
from looper.domain.checks.call_site_checks import SetFrom
from looper.domain.checks.leg_checks import TakesLegs
from looper.domain.checks.pin_checks import DelayBetween, PinFrequencyBetween, PulseWidthBetween
from looper.domain.checks.pwm_checks import DutyBetween, PwmFrequency, ReachesDuty, StaysOff
from looper.domain.model.pwm import PinDelay
from looper.domain.model.pwm_legs import PwmLeg
from looper.domain.model.triggers import Polarity

if TYPE_CHECKING:
    from looper.application.expectations import Expectations

#: How close a duty has to come to count as reached: a tenth of a percent.
DUTY_TOLERANCE = 0.001


def _microseconds(amount: float, unit: str) -> int:
    if unit not in UNITS:
        raise ValueError(f"a pulse width or a delay is in us, ms or s, not {unit}")
    return round(finite_seconds("amount", amount) * UNITS[unit])


class PwmExpectation:
    """What is expected of one PWM output, by its name in contract.toml."""

    def __init__(self, expectations: Expectations, name: str) -> None:
        self._expectations = expectations
        self._name = name
        expectations.reads_pwm(name)

    def duty_between(self, low: float, high: float) -> Expectations:
        """Expect the duty, 0 to 1, to stay within a range whenever the output is on."""
        return self._expectations.add(DutyBetween(self._name, low, high))

    def frequency(self, hertz: float, tol: float = 0.01) -> Expectations:
        """Expect the output to run at about a frequency; `tol` is relative, 0.01 for 1 %."""
        return self._expectations.add(PwmFrequency(self._name, hertz, tol))

    def reaches_duty(
        self, duty: float, within_s: float = float("inf"), tolerance: float = DUTY_TOLERANCE
    ) -> Expectations:
        """Expect the output to get to a duty while on, within so many seconds of the start."""
        return self._expectations.add(ReachesDuty(self._name, duty, tolerance, within_s))

    def stays_off(self) -> Expectations:
        """Expect the output to be off for the whole window."""
        return self._expectations.add(StaysOff(self._name))

    def takes_legs(self, *legs: PwmLeg) -> Expectations:
        """Expect a PWM leg to take these states in the window, one straight after the other.

        ``expect.pwm("U").takes_legs(PwmLeg.CHOP, PwmLeg.OFF, PwmLeg.LOW)``.
        The state the window begins in counts as the first; a change of the
        duty alone is no new state, and a stopped output is ``OFF``.

        Raises:
            ValueError: If no state is named, or the same one twice in a row.
        """
        check = TakesLegs(self._name, tuple(PwmLeg(leg) for leg in legs))
        self._expectations.reads_pwm_leg(self._name)
        return self._expectations.add(check)


class PinExpectation:
    """What is expected of one pin, by the name the firmware registered."""

    def __init__(self, expectations: Expectations, name: str) -> None:
        self._expectations = expectations
        self._name = name

    def pulse_width_between(self, low: float, high: float, unit: str = "us") -> Expectations:
        """Expect every whole high pulse to last within a range, in ``us``, ``ms`` or ``s``."""
        low_us, high_us = _microseconds(low, unit), _microseconds(high, unit)
        self._expectations.measures_pin(self._name)
        return self._expectations.add(PulseWidthBetween(self._name, low_us, high_us))

    def frequency_between(self, low_hz: float, high_hz: float) -> Expectations:
        """Expect every whole period, rising edge to rising edge, within a frequency range."""
        self._expectations.measures_pin(self._name)
        return self._expectations.add(PinFrequencyBetween(self._name, low_hz, high_hz))

    def set_from(self, path: str, line: int) -> Expectations:
        """Expect every change the firmware made to the pin to be set from one line of code.

        ``expect.pin("LED").set_from("app.c", 73)``: `path` is the file's
        name or the end of its path, compared at a directory edge. A window
        in which the firmware did not change the pin fails it; a change a
        client or a chain made is not the firmware's and is not looked at.
        Needs a server that names call sites (capability ``call_sites``).
        """
        self._expectations.names_lines_of(self._name)
        return self._expectations.add(SetFrom(self._name, path, line))

    def after(
        self,
        reference: str,
        reference_edge: Polarity = Polarity.RISE,
        edge: Polarity = Polarity.RISE,
    ) -> PinDelayExpectation:
        """Expect something of the delay from another pin's edges to this pin's.

        ``expect.pin("GATE").after("ZC").between(4.9, 5.1, unit="ms")``: each
        rising edge of ZC is answered by GATE's first rising edge at or after
        it and before ZC's next one. Needs a server that measures delays
        (capability ``pin_delay``).
        """
        delay = PinDelay(self._name, reference, Polarity(reference_edge), Polarity(edge))
        return PinDelayExpectation(self._expectations, delay)


class PinDelayExpectation:
    """What is expected of the delay from one pin's edges to another's."""

    def __init__(self, expectations: Expectations, delay: PinDelay) -> None:
        self._expectations = expectations
        self._delay = delay
        expectations.measures_delay(delay)

    def between(self, low: float, high: float, unit: str = "us") -> Expectations:
        """Expect every reference edge answered, each within a range in ``us``, ``ms`` or ``s``.

        A reference edge the pin did not answer before the next one fails
        it: a gate that stays away is not within range.
        """
        low_us, high_us = _microseconds(low, unit), _microseconds(high, unit)
        return self._expectations.add(DelayBetween(self._delay, low_us, high_us))
