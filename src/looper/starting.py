"""Reaching a simulation: the composition root.

The one place that names a concrete adapter. `run` starts `looper-srv run`
for a build definition and connects to the server it starts; `attach_board`
starts `looper-srv hardware` for a board at a debug probe; `connect`
attaches to one that is already serving. Each checks that the server speaks
the contract this library was built against, and hands back a `Simulation`.
"""

from __future__ import annotations

import os
import warnings
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

from looper.application.bench import Bench
from looper.application.ports import ContractNotServedError
from looper.application.server_list import running_servers
from looper.application.simulation import Simulation
from looper.domain.model.servers import AnnouncedServer
from looper.infrastructure.bench_run import BenchCommand, BenchRun
from looper.infrastructure.console import speak_utf8
from looper.infrastructure.grpc_inspector import CONTRACT_VERSION, GrpcInspector
from looper.infrastructure.hardware_command import HardwareCommand
from looper.infrastructure.looper_cli import (
    LooperCliRun,
    RunCommand,
    instrumentation_switches,
    program_of,
)
from looper.infrastructure.process_table import OsProcessTable
from looper.infrastructure.registry_dir import RegistryDir
from looper.infrastructure.secure_channel import NetworkCredentials

#: Where the command that runs the server can be given without code, for
#: example ``C:/looper/looper-srv.exe``.
LOOPER_SRV_VARIABLE = "LOOPER_SRV"
#: The older name of that variable, from the days of looper-core's ``looper-cli``.
#: Deprecated: still read when ``LOOPER_SRV`` is not set, with a warning.
LOOPER_CLI_VARIABLE = "LOOPER_CLI"
#: The server a test starts when nothing names another: looper-srv on the ``PATH``.
DEFAULT_SERVER = "looper-srv"


class ContractMismatchError(RuntimeError):
    """The server speaks a version of the contract this library does not."""


def servers(directory: str | Path | None = None) -> list[AnnouncedServer]:
    """The looper-srv that run on this PC, the most recently started first.

    Read from the registry directory every server keeps an entry in, or from
    `directory`; entries of servers that have gone are left out. A server
    found here is attached to with `connect`.
    """
    registry = RegistryDir(Path(directory) if directory is not None else None)
    return running_servers(registry, OsProcessTable())


def connect(
    address: str | AnnouncedServer,
    *,
    token: str | None = None,
    token_file: str | os.PathLike[str] | None = None,
    fingerprint: str | None = None,
) -> Simulation:
    """Attach to a `looper-srv run` that is already serving at `address`.

    A server on this PC alone takes plain gRPC. A server in the network (``--listen
    0.0.0.0:7000``) takes only TLS and its token: give `token` (or `token_file`, the file
    ``--token-file`` gave the server) and `fingerprint`, the SHA-256 of its certificate that
    ``looper-srv fingerprint`` prints on its machine. Without `fingerprint` the certificate it
    presents is trusted as it is, which a closed network may accept.

    Args:
        address: ``host:port``, or a server `servers` found.
        token: The server's token.
        token_file: A file that holds the token, instead of `token`.
        fingerprint: The SHA-256 of the server's certificate, grouped in any way.

    Raises:
        SimulationUnreachableError: If nothing answers there.
        CertificateMismatchError: If the server presents another certificate than `fingerprint`.
        ContractMismatchError: If it speaks another contract version.
        ValueError: For a found server that wants TLS or a token, and none was given.
    """
    credentials = _credentials(token, token_file, fingerprint)
    inspector = GrpcInspector(_dialled(address, credentials), credentials=credentials)
    return _attached(inspector, on_close=None)


def _credentials(
    token: str | None, token_file: str | os.PathLike[str] | None, fingerprint: str | None
) -> NetworkCredentials | None:
    """What the caller gave for a server in the network, or none for one on this PC alone."""
    if token is not None and token_file is not None:
        raise ValueError("give token or token_file, not both")
    if token_file is not None:
        token = Path(token_file).read_text(encoding="utf-8").strip()
    if token is None:
        if fingerprint is not None:
            raise ValueError("a fingerprint needs the server's token too")
        return None
    return NetworkCredentials(token=token, fingerprint=fingerprint)


def _dialled(address: str | AnnouncedServer, credentials: NetworkCredentials | None) -> str:
    """The address to dial, once a found server is known to take what the caller has."""
    if isinstance(address, str):
        return address
    if not address.reachable_without_credentials and credentials is None:
        raise ValueError(
            f"the server at {address.address} wants TLS and a token: "
            "give token (or token_file) and fingerprint"
        )
    return address.address


def run(
    definition: str | Path | None = None,
    *,
    virtual: bool = False,
    build: bool = True,
    server: str | Sequence[str] | None = None,
    looper_cli: str | Sequence[str] | None = None,
    time_model: str | None = None,
    time_params: Mapping[str, int] | None = None,
    record_calls: bool | None = None,
    profile: bool | None = None,
    track_allocations: bool | None = None,
    optimize: str | None = None,
    state: str | os.PathLike[str] | None = None,
    counting: bool = False,
) -> Simulation:
    """Build a simulation, start it, and attach to it.

    Args:
        definition: The build definition; ``looper.toml`` in the working
            directory when none is named.
        virtual: Run on a virtual clock, which only moves when told to.
        build: Build first, or start what was built last.
        server: The command that runs the server, as text or as a list, for
            example ``"../looper-srv/target/release/looper-srv"``. Defaults
            to the ``LOOPER_SRV`` environment variable, then ``looper-srv``
            on the ``PATH``.
        looper_cli: Deprecated: the old name of ``server``, from the days of
            looper-core's ``looper-cli``. Still taken, with a warning.
        time_model: The time model to run on in place of what looper.toml
            chooses, such as ``"adaptive"``; the run's `time_model` then says
            it came from here (``command_line``), and a restart keeps it.
        time_params: Its parameters, whole numbers, such as
            ``{"max_step_us": 500}``; one left out takes its default.
        record_calls: Journal every adapter call, or not: ``False`` is the
            fastest run. None leaves looper.toml's choice, which is on.
        profile: Weave every function for the profile, or not; None for
            looper.toml's choice.
        track_allocations: Put looper in front of the allocator, or not;
            None for looper.toml's choice.
        optimize: The optimisation level, ``"O0"`` to ``"O3"``, ``"Os"``,
            ``"Og"`` or ``"Oz"``; None for looper.toml's. A run that differs
            from looper.toml in any of these is built in a folder of its own,
            so switching back and forth rebuilds neither.
        state: Where the run keeps the flash and OTP of ``[flash]`` and
            ``[otp]``: ``"fresh"`` starts from an erased flash -- or the
            factory state ``[flash] initial_file`` names -- whatever the last
            run kept, and leaves what ``build/`` keeps alone; a directory
            keeps them there from run to run (a `Path`, not a string).
            ``"keep"`` or None for looper.toml's ``persist``, which stays the
            default: a test that needs a board as it leaves the factory says
            so, and one that counts boots across runs keeps working. Any other
            string -- ``""``, ``"Fresh"`` -- raises `ValueError`. No
            environment variable is involved, so it works alike on every
            platform. `run_bench` takes the same values for every member.
        counting: Start the counting build, in which every line counts how
            often it ran: what `Simulation.expect_used` and
            `Architect.module_usage` need.

    Raises:
        ServerStartError: If the server could not build, start or serve it.
        ContractMismatchError: If it speaks another contract version.
        TypeError: If both ``server`` and ``looper_cli`` are given.
        ValueError: For ``time_params`` without ``time_model``.
    """
    command = RunCommand(
        program=program_of(_server_named(server, looper_cli)),
        definition=Path(definition) if definition is not None else None,
        virtual=virtual,
        build=build,
        time_model=time_model,
        time_params=_time_params(time_model, time_params),
        record_calls=record_calls,
        profile=profile,
        track_allocations=track_allocations,
        optimize=optimize,
        state=state,
        counting=counting,
    )
    return _served(LooperCliRun.start(command))


def attach_board(
    definition: str | Path | None = None,
    *,
    probe: str | None = None,
    flash: bool = False,
    server: str | Sequence[str] | None = None,
) -> Simulation:
    """Start the server for a board at a debug probe, and attach to it (looper Pro).

    Starts ``looper-srv hardware definition [--probe P] [--flash]``, the way
    `run` starts a simulation. What comes back is a `Simulation` of the
    board: `watch_variable` and `write_variable` go through the probe,
    `target` says what its core does. Closing it stops the server and lets
    go of the probe; the board runs on.

    Args:
        definition: The definition whose ``[target]`` names the chip and the
            ELF; ``looper.toml`` in the working directory when none is named.
        probe: The probe, ``VID:PID[:SERIAL]`` as ``looper-srv probes`` lists
            it; None for ``[target] probe``, or the one probe there is.
        flash: Write the firmware into the flash, verify it and start it
            before serving.
        server: The command that runs the server, as for `run`.

    Raises:
        ServerStartError: If the server could not be started or ended before
            it served.
        ContractMismatchError: If it speaks another contract version.
    """
    command = HardwareCommand(
        program=program_of(server or _server_from_environment()),
        definition=Path(definition) if definition is not None else None,
        probe=probe,
        flash=flash,
    )
    return _served(LooperCliRun.start(command))


def _served(process: LooperCliRun) -> Simulation:
    """The simulation the started server serves; the server is stopped if attaching fails."""
    try:
        inspector = GrpcInspector(process.address)
        return _attached(inspector, on_close=process.stop)
    except BaseException:
        process.stop()
        raise


def run_bench(
    bench_file: str | Path,
    *,
    build: bool = True,
    server: str | Sequence[str] | None = None,
    record_calls: bool | None = None,
    profile: bool | None = None,
    track_allocations: bool | None = None,
    optimize: str | None = None,
    state: str | os.PathLike[str] | None = None,
) -> Bench:
    """Build every device of a bench, start the bench, and attach to each device's server.

    Starts ``looper-srv run --bench bench_file``. Every device runs on a
    halted virtual clock with a server of its own; ``bench.member("gateway")``
    is that device's `Simulation`. A bench is part of looper Pro.

    Args:
        bench_file: The ``bench.toml``: its ``[[members]]``, the first
            leading, and its ``[[joins]]``.
        build: Build the members first, or start what was built last.
        server: The command that runs the server, as for `run`.
        record_calls: As for `run`, for every member.
        profile: As for `run`, for every member.
        track_allocations: As for `run`, for every member.
        optimize: As for `run`, for every member.
        state: As for `run`, for every member: ``"fresh"`` starts each from an
            erased flash or its factory state; a directory (a `Path`) keeps
            each member's in one of its own, ``<directory>/gateway/flash.bin``;
            ``"keep"`` or None leaves it to each definition's ``persist``.

    Raises:
        BenchProLockedError: If the licence does not unlock a bench; the
            message is the server's sentence. It is a `ServerStartError` and
            a `ProFeatureLockedError`.
        ServerStartError: If the bench could not be built or started; the
            message is the server's sentence.
        ContractMismatchError: If a server speaks another contract version.
        ValueError: For a ``state`` that is another word.
    """
    options = instrumentation_switches(record_calls, profile, track_allocations, optimize)
    command = BenchCommand(
        program=program_of(server or _server_from_environment()),
        bench_file=Path(bench_file),
        build=build,
        options=tuple(options),
        state=state,
    )
    process = BenchRun.start(command)
    members: dict[str, Simulation] = {}
    try:
        return _bench_of(process, members)
    except BaseException:
        for simulation in members.values():
            simulation.close()
        process.stop()
        raise


def _bench_of(process: BenchRun, members: dict[str, Simulation]) -> Bench:
    """The bench of every member's server; `members` fills as each is attached to."""
    leader = _attached(GrpcInspector(process.leader_address), on_close=None)
    leader_name = _own_name(leader)
    members[leader_name] = leader
    for name, address in process.member_addresses.items():
        members[name] = _member_at(address)
    return Bench(members, leader_name, on_close=_discarding(process.stop), attach=_member_at)


def _member_at(address: str) -> Simulation:
    """A device of the bench through its own server, which the bench does not stop."""
    return _attached(GrpcInspector(address), on_close=None)


def _own_name(simulation: Simulation) -> str:
    """The name the bench gives the device of this server, as its server says."""
    device = simulation.bench_state().this_device
    return device.name if device is not None else simulation.firmware_name


def _attached(inspector: GrpcInspector, on_close: Callable[[], object] | None) -> Simulation:
    """A simulation over the inspector, once its contract is known to match.

    The standard streams speak UTF-8 from here on, so that a script prints the
    server's sentences as they are (`looper.infrastructure.console`).
    """
    speak_utf8()
    simulation = _described(inspector, on_close)
    spoken = simulation.description.contract_version
    if spoken != CONTRACT_VERSION:
        simulation.close()
        raise ContractMismatchError(
            f"the server speaks contract version {spoken}, this library {CONTRACT_VERSION}; "
            "update whichever is older"
        )
    return simulation


def _described(inspector: GrpcInspector, on_close: Callable[[], object] | None) -> Simulation:
    """A simulation over the inspector, or a mismatch when the server lacks the contract.

    A server that knows no method of this contract's service speaks another
    version of it: the package name carries the version.
    """
    try:
        return Simulation(inspector, _discarding(on_close))
    except ContractNotServedError as error:
        inspector.close()
        raise ContractMismatchError(
            f"the server does not speak contract version {CONTRACT_VERSION}; "
            "update whichever is older"
        ) from error


def _discarding(action: Callable[[], object] | None) -> Callable[[], None] | None:
    """The action, with whatever it returns left unread."""
    if action is None:
        return None

    def discarded() -> None:
        action()

    return discarded


def _server_named(
    server: str | Sequence[str] | None, looper_cli: str | Sequence[str] | None
) -> str | Sequence[str]:
    """The server the caller named, under its name or its deprecated one, or the environment's."""
    if looper_cli is not None:
        if server is not None:
            raise TypeError("name the server once: looper_cli= is the deprecated name of server=")
        warnings.warn(
            "looper.run(looper_cli=...) is deprecated; use looper.run(server=...)",
            DeprecationWarning,
            stacklevel=3,
        )
        return looper_cli
    return server or _server_from_environment()


def _time_params(
    time_model: str | None, given: Mapping[str, int] | None
) -> tuple[tuple[str, int], ...]:
    """The parameters as the command line takes them; only with a model."""
    if given and time_model is None:
        raise ValueError("time_params need a time_model to belong to")
    return tuple((name, int(value)) for name, value in (given or {}).items())


def _server_from_environment() -> str:
    """The server the environment names, or looper-srv."""
    named = os.environ.get(LOOPER_SRV_VARIABLE)
    if named:
        return named
    older = os.environ.get(LOOPER_CLI_VARIABLE)
    if older:
        warnings.warn(
            f"{LOOPER_CLI_VARIABLE} is deprecated; name the server in {LOOPER_SRV_VARIABLE}",
            DeprecationWarning,
            stacklevel=4,
        )
        return older
    return DEFAULT_SERVER
