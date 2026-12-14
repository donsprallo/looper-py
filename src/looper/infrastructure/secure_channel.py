"""A channel to a looper-srv in the network: TLS to its own certificate, and its token.

A server that listens in the network (``--listen 0.0.0.0:7000``) speaks only TLS, with a
certificate it signed itself for ``localhost`` and its computer's name, and serves a call only
with its token as ``authorization: Bearer <token>`` (looper-srv, docs/running.md, "The guard").
No authority vouches for that certificate, so the client pins it: the SHA-256 of the
certificate the server presents must be the fingerprint the client was given
(``looper-srv fingerprint`` on the server's machine prints it). Without a fingerprint the
presented certificate is trusted as it is, which a closed network such as a Docker network may
accept.
"""

from __future__ import annotations

import hashlib
import ssl
from dataclasses import dataclass
from typing import Any

import grpc

#: The name the server's certificate is made for, whatever address it is dialled at.
CERTIFICATE_NAME = "localhost"


class CertificateMismatchError(ConnectionError):
    """The server presents another certificate than the fingerprint says: not the server meant."""


@dataclass(frozen=True)
class NetworkCredentials:
    """What a client needs for a server in the network: its token and, best, its fingerprint."""

    token: str
    fingerprint: str | None = None


def normalised_fingerprint(text: str) -> str:
    """A SHA-256 as 64 lower-case hex digits, however it is grouped (``4FA2 910C …``, ``4f:a2``)."""
    digits = "".join(character for character in text if character not in " :-\t\n").lower()
    if len(digits) != 64 or any(character not in "0123456789abcdef" for character in digits):
        raise ValueError(f"{text!r} is no SHA-256 fingerprint: give 64 hex digits")
    return digits


def host_and_port(address: str) -> tuple[str, int]:
    """``host:port`` or ``[v6]:port`` split."""
    host, _, port = address.rpartition(":")
    if not host or not port.isdigit():
        raise ValueError(f"{address!r} is no host:port")
    return host.strip("[]"), int(port)


def presented_certificate(address: str, fingerprint: str | None) -> bytes:
    """The PEM certificate the server at `address` presents, once it is the one pinned.

    Raises:
        CertificateMismatchError: If its SHA-256 is not `fingerprint`.
    """
    pem = ssl.get_server_certificate(host_and_port(address), timeout=10)
    if fingerprint is not None:
        presented = hashlib.sha256(ssl.PEM_cert_to_DER_cert(pem)).hexdigest()
        if presented != normalised_fingerprint(fingerprint):
            raise CertificateMismatchError(
                f"the server at {address} presents the certificate {presented}, "
                f"not {normalised_fingerprint(fingerprint)}: it is not the server meant"
            )
    return pem.encode("ascii")


def secure_channel(
    address: str, credentials: NetworkCredentials, options: list[tuple[str, Any]]
) -> grpc.Channel:
    """A channel over TLS to the server's pinned certificate, carrying its token on every call."""
    certificate = presented_certificate(address, credentials.fingerprint)
    channel_credentials = grpc.composite_channel_credentials(
        grpc.ssl_channel_credentials(root_certificates=certificate),
        grpc.access_token_call_credentials(credentials.token),
    )
    return grpc.secure_channel(
        address,
        channel_credentials,
        options=[*options, ("grpc.ssl_target_name_override", CERTIFICATE_NAME)],
    )
