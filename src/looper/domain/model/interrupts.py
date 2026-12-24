"""The firmware's interrupt sources and the lock, as the server reports them (free).

Times are simulated microseconds; every text is the server's.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class InterruptSource:
    """One interrupt source and what it did in this boot.

    Attributes:
        source_id: Its number, which a pend names.
        name: Its name in contract.toml, ``EXTI0``.
        kind_text: What makes it due, ``timer, every 1 ms``.
        handler: The firmware's function that handles it; empty without one.
        line: Its number on the interrupt controller, the ``line`` of
            contract.toml as the build worked it out: 6 for ``EXTI0_IRQn``
            on an STM32, a vector number on a PIC32. 0 as well before the
            firmware called an interrupt role (`Interrupts.installed`).
        is_raisable: Whether a test may pend it.
        state_text: ``idle``, ``pending``, ``running`` or ``disabled``.
        period_us: A timer's configured period; 0 for any other source.
        rate_hz: Entries of its ISR per second of simulated time, measured
            between the first entry and the last; 0 before the second.
        period_min_us: The shortest time between two entries, measured; 0
            before the second.
        period_max_us: The longest time between two entries, measured.
        host_max_ns: The longest the host spent inside its ISR, in host
            nanoseconds -- not simulated time.
        load_permille: Its ISR's share of the target CPU over the load
            window, in thousandths; 0 unless the time model is ``cycles``.
        load_text: That share as the server writes it, ``3.2 % CPU``; empty
            unless the time model is ``cycles``.
    """

    source_id: int
    name: str
    kind_text: str = ""
    handler: str = ""
    line: int = 0
    priority: int = 0
    enabled: bool = False
    pending: bool = False
    raised: int = 0
    handled: int = 0
    lost: int = 0
    latency_max_us: int = 0
    latency_mean_us: int = 0
    duration_max_us: int = 0
    duration_mean_us: int = 0
    period_us: int = 0
    rate_hz: float = 0.0
    period_min_us: int = 0
    period_max_us: int = 0
    host_max_ns: int = 0
    is_raisable: bool = False
    state_text: str = ""
    load_permille: int = 0
    load_text: str = ""


@dataclass(frozen=True)
class ContextLoad:
    """One context's share of the target CPU under the time model ``cycles``.

    Attributes:
        context: ``main``, ``isr/TIM2``, ``task/blink`` or ``idle`` -- the
            time no context spent computing.
        name: How a reader calls it, ``main loop`` or ``TIM2``.
        load_permille: Its share of the load window, in thousandths.
        load_text: The share as the server writes it, ``3.2 % CPU``.
        cycles: The target cycles it ran in the window.
    """

    context: str
    name: str = ""
    load_permille: int = 0
    load_text: str = ""
    cycles: int = 0


@dataclass(frozen=True)
class InterruptLock:
    """The global lock in this boot.

    Attributes:
        disabled_now: Whether interrupts are masked now.
        sections: How often it was taken and given back.
        longest_us: Its longest section.
        total_us: Every section together.
    """

    disabled_now: bool = False
    sections: int = 0
    longest_us: int = 0
    total_us: int = 0


@dataclass(frozen=True)
class Interrupts:
    """Every source, the lock, and what the numbers mean.

    Attributes:
        installed: Whether the firmware called an interrupt role yet, so
            that the counts are live.
        note: The server's word on the time model, or why nothing is there.
        target_time: Whether durations are target time (the time model
            ``cycles``); otherwise computing takes no simulated time.
        loads: Every context's share of the target CPU, most first, idle
            among them; empty unless the time model is ``cycles``.
        load_window_text: How far back the loads look, ``over the last 1 s
            of simulated time``.
    """

    sources: tuple[InterruptSource, ...] = field(default_factory=tuple)
    lock: InterruptLock = field(default_factory=InterruptLock)
    installed: bool = False
    note: str = ""
    target_time: bool = False
    loads: tuple[ContextLoad, ...] = field(default_factory=tuple)
    load_window_text: str = ""

    def load(self, context: str) -> ContextLoad:
        """The load of a context, ``main`` or ``isr/TIM2``.

        Raises:
            KeyError: If it ran nothing in the window, or the model is not ``cycles``.
        """
        for load in self.loads:
            if load.context == context:
                return load
        raise KeyError(f"there is no load of {context}")

    def source(self, name: str) -> InterruptSource:
        """The source of a name.

        Raises:
            KeyError: If there is none.
        """
        for source in self.sources:
            if source.name == name:
                return source
        raise KeyError(f"there is no interrupt source called {name}")
