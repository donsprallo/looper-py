"""A server in the network: its certificate pinned, its token sent, mistakes refused."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from looper import starting
from looper.infrastructure import secure_channel
from looper.infrastructure.secure_channel import (
    CertificateMismatchError,
    NetworkCredentials,
    host_and_port,
    normalised_fingerprint,
    presented_certificate,
)

DIGEST = hashlib.sha256(b"the certificate").hexdigest()


@pytest.fixture
def presented(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, int]]:
    asked: list[tuple[str, int]] = []

    def certificate(address: tuple[str, int], timeout: float) -> str:
        asked.append(address)
        return "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----\n"

    monkeypatch.setattr(secure_channel.ssl, "get_server_certificate", certificate)
    monkeypatch.setattr(secure_channel.ssl, "PEM_cert_to_DER_cert", lambda _pem: b"the certificate")
    return asked


def test_a_fingerprint_is_taken_however_it_is_grouped() -> None:
    grouped = " ".join(DIGEST[i : i + 4].upper() for i in range(0, 64, 4))

    assert normalised_fingerprint(grouped) == DIGEST
    assert normalised_fingerprint(":".join(DIGEST[i : i + 2] for i in range(0, 64, 2))) == DIGEST
    with pytest.raises(ValueError, match="no SHA-256 fingerprint"):
        normalised_fingerprint("4FA2 910C")


def test_an_address_is_split_into_host_and_port() -> None:
    assert host_and_port("blinky:7000") == ("blinky", 7000)
    assert host_and_port("[::1]:7000") == ("::1", 7000)
    with pytest.raises(ValueError, match="no host:port"):
        host_and_port("blinky")


def test_the_pinned_certificate_is_trusted_and_another_refused(presented: list) -> None:
    assert presented_certificate("blinky:7000", DIGEST).startswith(b"-----BEGIN CERTIFICATE")
    assert presented == [("blinky", 7000)]

    with pytest.raises(CertificateMismatchError, match="it is not the server meant"):
        presented_certificate("blinky:7000", "0" * 64)


def test_without_a_fingerprint_the_presented_certificate_is_taken(presented: list) -> None:
    assert presented_certificate("blinky:7000", None).startswith(b"-----BEGIN")


def test_the_token_comes_as_given_or_from_its_file(tmp_path: Path) -> None:
    file = tmp_path / "token"
    file.write_text("ABC234\n", encoding="utf-8")

    assert starting._credentials("ABC234", None, DIGEST) == NetworkCredentials("ABC234", DIGEST)
    assert starting._credentials(None, file, None) == NetworkCredentials("ABC234", None)
    assert starting._credentials(None, None, None) is None
    with pytest.raises(ValueError, match="not both"):
        starting._credentials("ABC234", file, None)
    with pytest.raises(ValueError, match="needs the server's token"):
        starting._credentials(None, None, DIGEST)
