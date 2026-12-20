"""Break before make, judged over a window's groups as the runtime judges its rule.

Each net the pattern names, going from one set of partners to another, must
be connected to none for at least the gap in between. Going straight from
one set to another -- an overlap, or a transfer in no time -- breaks it
whatever the gap. A bounce counts: it is a moment alone, and partners that
come back are the same ones. The first partners a net ever gets break
nothing.

The groups are taken instant by instant: every group mark of one
microsecond and network first, then the judging, as the runtime judges
once its groups have settled. A net alone at the window's start has no
known past: like a net the runtime has not seen connected, its first
partners break nothing.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass
from itertools import groupby

from looper.domain.model.switching_marks import (
    EVERY_NETWORK,
    SwitchingMark,
    SwitchingMarkKind,
    SwitchingRecord,
)


@dataclass(frozen=True)
class GapBreak:
    """A net that changed partners too soon.

    Attributes:
        network: The network.
        net: The net.
        at_us: When it took its new partners.
        gap_us: How long it stood alone before; 0 for an overlap.
    """

    network: str
    net: str
    at_us: int
    gap_us: int


@dataclass
class _WatchedNet:
    """What the judging knows of one net: the runtime's watched net."""

    alone_since_us: int
    partners: frozenset[str] = frozenset()
    connected: bool = False
    known: bool = False

    def take(self, partners: frozenset[str], now_us: int, min_gap_us: int) -> int | None:
        """Take the net's partners at `now_us`; the gap it had when that breaks the rule."""
        was_connected = self.connected
        gap_us = 0 if was_connected else now_us - self.alone_since_us
        self.connected = bool(partners)
        if not partners:
            self.alone_since_us = now_us if was_connected else self.alone_since_us
            return None
        before, self.partners = self.partners, partners
        if not self.known or not before or partners == before:
            self.known = True
            return None
        return gap_us if was_connected or gap_us < min_gap_us else None


def matches(pattern: str, name: str) -> bool:
    """Whether `name` matches `pattern`, ``*`` for any text, capitals and small letters alike."""
    wildcard = ".*".join(re.escape(piece) for piece in pattern.split("*"))
    return re.fullmatch(wildcard, name, flags=re.IGNORECASE) is not None


def gap_breaks(
    record: SwitchingRecord, pattern: str, min_gap_us: int, network: str = EVERY_NETWORK
) -> tuple[GapBreak, ...]:
    """Every change of partners of a net matching `pattern` that broke break before make."""
    judging = _Judging(record, pattern, min_gap_us)
    instants = sorted(_group_marks(record, network), key=_instant)
    for (at_us, name), marks in groupby(instants, _instant):
        judging.settle(name, at_us, tuple(marks))
    return tuple(judging.breaks)


def _group_marks(record: SwitchingRecord, network: str) -> Iterator[SwitchingMark]:
    for mark in record.marks:
        in_network = network in (EVERY_NETWORK, mark.network)
        if mark.kind is SwitchingMarkKind.GROUP and mark.group is not None and in_network:
            yield mark


def _instant(mark: SwitchingMark) -> tuple[int, str]:
    return mark.sim_us, mark.network


class _Judging:
    """The groups of each network as they stand, and the nets the rule watches."""

    def __init__(self, record: SwitchingRecord, pattern: str, min_gap_us: int) -> None:
        self._pattern = pattern
        self._min_gap_us = min_gap_us
        self._start_us = record.start_us
        self._groups: dict[tuple[str, str], frozenset[str]] = {}
        self._watched: dict[tuple[str, str], _WatchedNet] = {}
        self.breaks: list[GapBreak] = []
        for name, group in record.start_groups:
            self._stand(name, frozenset(group.nets))
            for net in group.nets:
                self._start_watching(name, net)

    def settle(self, network: str, at_us: int, marks: tuple[SwitchingMark, ...]) -> None:
        """Take one instant's groups of a network, then judge every net they touched."""
        touched: list[str] = []
        for mark in marks:
            nets = frozenset(mark.group.nets if mark.group else ())
            self._stand(network, nets)
            touched.extend(net for net in sorted(nets) if matches(self._pattern, net))
        for net in dict.fromkeys(touched):
            self._judge(network, net, at_us)

    def _stand(self, network: str, nets: frozenset[str]) -> None:
        for net in nets:
            self._groups[network, net] = nets

    def _start_watching(self, network: str, net: str) -> None:
        if not matches(self._pattern, net):
            return
        partners = self._groups[network, net] - {net}
        self._watched[network, net] = _WatchedNet(
            self._start_us, partners, connected=bool(partners), known=bool(partners)
        )

    def _judge(self, network: str, net: str, at_us: int) -> None:
        watched = self._watched.setdefault((network, net), _WatchedNet(self._start_us))
        partners = self._groups.get((network, net), frozenset()) - {net}
        gap_us = watched.take(partners, at_us, self._min_gap_us)
        if gap_us is not None:
            self.breaks.append(GapBreak(network, net, at_us, gap_us))
