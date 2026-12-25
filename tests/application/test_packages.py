"""The project's packages: read through the port, and looked up by name."""

from __future__ import annotations

import pytest

from doubles import ScriptedInspector
from looper import Package, Packages, Simulation


def test_the_packages_are_read_and_found_by_name() -> None:
    inspector = ScriptedInspector()
    chips = Package("looper-chips", version="0.3.0")
    inspector.packages = Packages("fits", packages=(chips, Package("looper-rt-sdk")))

    packages = Simulation(inspector).packages()

    assert packages.named("looper-chips") is chips
    assert [one.name for one in packages] == ["looper-chips", "looper-rt-sdk"]


def test_a_missing_package_names_what_there_is() -> None:
    with pytest.raises(KeyError, match="the packages: looper-chips"):
        Packages(packages=(Package("looper-chips"),)).named("bme280")
    with pytest.raises(KeyError, match="This project uses no packages"):
        Packages(empty_text="This project uses no packages.").named("bme280")
