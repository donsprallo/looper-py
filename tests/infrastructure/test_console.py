"""The standard streams print the server's sentences in UTF-8 outside a console window."""

from __future__ import annotations

import io

import pytest

from looper.infrastructure.console import speak_utf8

SENTENCE = "Restarted at 0 s · same build → adaptive"


def a_stream(encoding: str) -> tuple[io.BytesIO, io.TextIOWrapper]:
    """A text stream over bytes, as Python opens a pipe in that encoding."""
    raw = io.BytesIO()
    return raw, io.TextIOWrapper(raw, encoding=encoding, errors="strict")


def test_a_pipe_in_the_legacy_code_page_is_written_in_utf8(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTHONIOENCODING", raising=False)
    raw, stream = a_stream("cp1252")
    stream.write("before ")

    speak_utf8([stream])
    stream.write(SENTENCE)
    stream.flush()

    assert raw.getvalue() == ("before " + SENTENCE).encode("utf-8")


def test_an_encoding_the_user_chose_is_left_alone(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYTHONIOENCODING", "cp1252")
    _, stream = a_stream("cp1252")

    speak_utf8([stream])

    assert stream.encoding == "cp1252"


def test_a_stream_already_in_utf8_is_left_alone(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTHONIOENCODING", raising=False)
    _, stream = a_stream("utf-8")

    speak_utf8([stream])

    assert stream.errors == "strict"
