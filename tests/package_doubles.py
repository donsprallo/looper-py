"""The packages of the scripted inspector: one list, as a test puts it there."""

from __future__ import annotations

from looper.domain.model.packages import Packages


class ScriptedPackages:
    """Answers with the packages a test gave it."""

    def __init__(self) -> None:
        self.packages = Packages()

    def read_packages(self) -> Packages:
        return self.packages
