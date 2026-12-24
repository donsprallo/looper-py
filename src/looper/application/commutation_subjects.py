"""What a test can expect of several PWM legs together: the commutation of a motor (free).

``check.commutation("U", "V", "W").follows(looper.SIX_STEP_FORWARD)``. The
window reads the phases as `check.pwm` does; a simulation without PWM legs
refuses the evaluation with a sentence that says so.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING

from looper.application.arguments import whole_number
from looper.domain.checks.leg_checks import CommutationFollows
from looper.domain.model.pwm_legs import PwmLeg

if TYPE_CHECKING:
    from looper.application.expectations import Expectations


class CommutationExpectation:
    """What is expected of the phases of one motor, by their names in contract.toml."""

    def __init__(self, expectations: Expectations, phases: tuple[str, ...]) -> None:
        self._expectations = expectations
        self._phases = phases
        for phase in phases:
            expectations.reads_pwm_leg(phase)

    def follows(
        self, sequence: Iterable[Iterable[PwmLeg]], at_least: int | None = None
    ) -> Expectations:
        """Expect every joint state of the phases to be the next step of a cyclic table.

        `sequence` has one state per phase in each step, in the order the
        phases were named: `SIX_STEP_FORWARD`, `SIX_STEP_BACKWARD` or a table
        of your own. Phases that change at the same nanosecond make one step.
        The window may begin at any step, or with every phase floating; from
        the first step on, a step skipped, taken back or repeated after
        something else fails it, and so does a phase left floating or the
        motor stopped.

        `at_least` is how many commutations the window has to hold, one round
        of the table when left out, so that a motor that never turned fails.

        Raises:
            ValueError: If the table does not fit the phases or names a step twice.
        """
        table = tuple(tuple(PwmLeg(leg) for leg in step) for step in sequence)
        wanted = len(table) if at_least is None else whole_number("at_least", at_least, minimum=1)
        return self._expectations.add(CommutationFollows(self._phases, table, wanted))
