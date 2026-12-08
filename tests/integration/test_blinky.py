"""The blinky test firmware of looper, run and checked from a test.

The whole path a user takes: looper-srv builds the firmware, starts it on a
virtual clock and serves it; this library attaches, sets the scene and
expects things of it. The firmware blinks every 500 ms, and every 100 ms
while the button is pressed.

Needs a looper-docs checkout beside this one and a C compiler, and skips
without them. ``LOOPER_FIXTURES`` points at the fixtures elsewhere.
"""

from __future__ import annotations

import os
import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

import looper
from server_under_test import FIXTURES, server_command

# The findings are part of looper Pro. looper-srv is a debug build from a checkout,
# where the development switch unlocks Pro, so no licence is needed here.
os.environ["LOOPER_DEV_EDITION"] = "pro"

DEFINITION = FIXTURES / "blinky" / "looper.toml"


@pytest.fixture(scope="module")
def simulation() -> Iterator[looper.Simulation]:
    """The blinky example, built, started on a halted clock and attached to."""
    if not DEFINITION.is_file():
        pytest.skip(f"no fixture at {DEFINITION}")
    if shutil.which("gcc") is None and shutil.which("clang") is None:
        pytest.skip("no C compiler on PATH")
    with looper.run(DEFINITION, virtual=True, server=server_command()) as started:
        yield started


def test_the_server_says_what_it_runs(simulation: looper.Simulation) -> None:
    assert simulation.firmware_name == "blinky"
    assert simulation.clock_mode is looper.ClockMode.HELD
    assert Path(simulation.definition_path) == DEFINITION.resolve()


def test_the_clock_stands_still_until_time_is_let_pass(simulation: looper.Simulation) -> None:
    before = simulation.simulated_seconds

    assert simulation.simulated_seconds == before
    simulation.advance(0.5)
    assert simulation.simulated_seconds - before == pytest.approx(0.5, abs=0.001)


def test_the_led_blinks_and_the_firmware_stays_shallow(simulation: looper.Simulation) -> None:
    check = simulation.expect()
    check.firmware_is_alive()
    check.call("adapter_blinky_gpio_set").happened_at_least(2)
    check.stack().no_deeper_than(64)

    report = check.evaluate(for_seconds=1.0)

    assert report, report.summary


def test_pressing_the_button_makes_it_blink_faster(simulation: looper.Simulation) -> None:
    button = next(pin for pin in simulation.pins() if pin.name == "BUTTON_MODE")
    pressed = simulation.toggle_pin(button.pin_id)

    check = simulation.expect()
    check.call("adapter_blinky_gpio_set").happened_at(10.0, tolerance=0.05)
    report = check.evaluate(for_seconds=2.0)

    simulation.toggle_pin(button.pin_id)
    assert report, f"button driven {pressed}\n{report.summary}"


def test_the_led_is_set_from_its_line_in_app_c(simulation: looper.Simulation) -> None:
    if "call_sites" not in simulation.description.capabilities:
        pytest.skip("this looper-srv does not name call sites")
    check = simulation.expect()
    check.pin("LED_STATUS").set_from("app.c", 198)

    report = check.evaluate(for_seconds=1.5)

    assert report, report.summary
    assert "app.c:198 in app_step()" in report.outcomes[0].observed


def test_a_line_the_led_is_not_set_from_fails_and_names_the_one_it_is(
    simulation: looper.Simulation,
) -> None:
    if "call_sites" not in simulation.description.capabilities:
        pytest.skip("this looper-srv does not name call sites")
    check = simulation.expect()
    check.pin("LED_STATUS").set_from("app.c", 118)

    report = check.evaluate(for_seconds=1.5)

    assert not report
    assert "app.c:198 in app_step()" in report.outcomes[0].observed


def test_a_single_trigger_holds_the_run_just_after_the_led_changes(
    simulation: looper.Simulation,
) -> None:
    led = simulation.pin("LED_STATUS")
    trigger = simulation.triggers.arm(looper.Edge(led.pin_id), post_us=1_000)
    try:
        simulation.advance(2.0)
        fired = simulation.triggers.current(trigger)
        held_at_us = round(simulation.simulated_seconds * 1_000_000)
    finally:
        simulation.triggers.disarm_own()

    assert fired.state is looper.TriggerState.HELD
    assert fired.fires == 1
    assert held_at_us == fired.last_fired_at_us + 1_000


def test_a_normal_trigger_counts_every_edge_and_lets_the_run_go_on(
    simulation: looper.Simulation,
) -> None:
    led = simulation.pin("LED_STATUS")
    rising = looper.Edge(led.pin_id, looper.Polarity.RISE)
    trigger = simulation.triggers.arm(rising, mode=looper.TriggerMode.NORMAL)
    before = simulation.simulated_seconds
    try:
        simulation.advance(2.0)
        counted = simulation.triggers.current(trigger)
    finally:
        simulation.triggers.disarm_own()

    assert simulation.simulated_seconds - before == pytest.approx(2.0, abs=0.001)
    assert counted.fires >= 2
    assert counted.state is looper.TriggerState.ARMED


def test_the_profile_ranks_the_application_step_heaviest_of_the_firmware(
    simulation: looper.Simulation,
) -> None:
    check = simulation.expect()
    check.profile().heaviest_is("app_step")

    report = check.evaluate(for_seconds=0.5)
    app_step = simulation.profile().entry("app_step")

    assert report, report.summary
    assert app_step is not None
    assert app_step.calls >= 400
    assert Path(app_step.source_path).name == "app.c"


def test_the_architecture_holds_no_finding_the_baseline_does_not(
    simulation: looper.Simulation,
) -> None:
    findings = simulation.findings()

    assert findings.is_complete, findings.note
    assert findings.findings
    assert findings.new() == (), [one.title for one in findings.new()]


def test_a_motor_model_closes_the_loop_around_the_speed_controller(
    simulation: looper.Simulation,
) -> None:
    motor = simulation.model("DcMotor")
    graph = (
        looper.SignalGraph()
        .generator("setpoint", looper.Signal("constant", offset=100.0))
        .generator("no load", looper.Signal("constant"))
        # The firmware drives an H bridge: its PWM's mean duty in percent, a direction, an enable.
        .channel("duty", simulation.channel("MOTOR_DUTY").channel_id)
        .pin("direction", simulation.pin("MOTOR_DIR").pin_id)
        .pin("enable", simulation.pin("MOTOR_EN").pin_id)
        .generator("supply", looper.Signal("constant", offset=24.0))
        .model(
            "bridge",
            "HBridge",
            inputs=["duty", "direction", "enable", "supply"],
            parameters={"full_scale": 100.0},
        )
        .model("motor", motor.name, inputs=["bridge", "no load"])
        .drive(simulation.channel("SPEED_SETPOINT").channel_id, "setpoint")
        .drive(simulation.channel("MOTOR_SPEED").channel_id, "motor", motor.output("speed"))
    )
    simulation.apply_signal_graph(graph)
    try:
        simulation.advance(0.5)
        speed = simulation.channel("MOTOR_SPEED").value
    finally:
        simulation.apply_signal_graph(looper.SignalGraph())

    assert speed > 1.0


def test_a_chain_marks_every_rise_of_the_led_inside_the_simulation(
    simulation: looper.Simulation,
) -> None:
    led = simulation.pin("LED_STATUS")
    graph = (
        looper.SignalGraph()
        .when("rises", looper.Edge(led.pin_id, looper.Polarity.RISE), group="echo")
        .mark("noted", "LED on", after="rises", group="echo")
        .group("echo", "Echo")
    )
    simulation.apply_signal_graph(graph)
    try:
        simulation.advance(2.0)
        states = {state.key: state for state in simulation.chains()}
    finally:
        simulation.apply_signal_graph(looper.SignalGraph())

    assert states["rises"].fires >= 2
    assert states["noted"].fires == states["rises"].fires
    assert states["rises"].summary_text == "LED_STATUS rises"


def test_a_clock_counted_and_delayed_marks_every_third_period(
    simulation: looper.Simulation,
) -> None:
    graph = (
        looper.SignalGraph()
        .when("tick", looper.Clock(period_us=100_000))
        .counter("third", 3, after="tick")
        .delay("later", 10_000, after="third")
        .mark("noted", "third tick", after="later")
    )
    simulation.apply_signal_graph(graph)
    try:
        simulation.advance(1.0)
        states = {state.key: state for state in simulation.chains()}
    finally:
        simulation.apply_signal_graph(looper.SignalGraph())

    assert states["tick"].fires >= 9
    assert states["noted"].fires == states["tick"].fires // 3
    assert states["third"].summary_text == "every 3rd"
