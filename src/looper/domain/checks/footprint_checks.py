"""What one can expect of the firmware's size on the target (looper-srv#12).

The budgets are the build's own, set in ``looper.toml`` (``[target] budget``);
the server says where each region stands against its budget and its length.
A check here only asks whether every region -- or one -- fits, so that a CI
run fails the day the firmware outgrows its flash or its RAM.
"""

from __future__ import annotations

from dataclasses import dataclass

from looper.domain.checks.check import Check
from looper.domain.model import Observation, Outcome

NOT_READ = "the footprint was not read"


@dataclass(frozen=True)
class FootprintWithinBudget(Check):
    """Every region of the target -- or the one named -- fits its budget and itself."""

    region: str = ""

    def evaluate(self, observed: Observation) -> Outcome:
        """Compare where the regions stand with their budgets."""
        subject = f"the footprint's {self.region}" if self.region else "the footprint"
        expected = "within its budget" if self.region else "every region within its budget"
        footprint = observed.footprint
        if footprint is None:
            return Outcome(subject, expected, NOT_READ, met=False)
        if not footprint.available:
            return Outcome(subject, expected, footprint.unavailable_text, met=False)
        regions = [one for one in footprint.regions if not self.region or one.name == self.region]
        if not regions:
            return Outcome(
                subject, expected, footprint.source_text or f"no region {self.region}", met=False
            )
        over = [
            f"{one.name} {one.state_text or one.used_text}"
            for one in regions
            if not one.is_within_budget
        ]
        if over:
            return Outcome(subject, expected, "; ".join(over), met=False)
        return Outcome(subject, expected, footprint.summary_text, met=True)
