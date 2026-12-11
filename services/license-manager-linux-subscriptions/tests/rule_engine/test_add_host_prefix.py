"""Tests for ``add_host_prefix`` — the ``@endpoint`` trait ``hostPrefix``
with its ``@hostLabel`` values is prepended to the resolved endpoint host."""

from __future__ import annotations

import pytest

from capo_license_manager_linux_subscriptions._rule_engine._endpoint_runtime import EndpointError, add_host_prefix


def test_static_prefix() -> None:
    assert (
        add_host_prefix("https://states.us-east-1.amazonaws.com", "sync-")
        == "https://sync-states.us-east-1.amazonaws.com"
    )


def test_label_is_expanded() -> None:
    assert (
        add_host_prefix("https://example.org", "{foo}.data.", {"foo": "abc"})
        == "https://abc.data.example.org"
    )


def test_several_labels() -> None:
    assert (
        add_host_prefix(
            "https://example.org", "{foo}-{bar}.data.", {"foo": "abc", "bar": "def"}
        )
        == "https://abc-def.data.example.org"
    )


def test_port_path_and_query_are_kept() -> None:
    assert (
        add_host_prefix("http://localhost:4566/base?a=1", "{foo}.", {"foo": "abc"})
        == "http://abc.localhost:4566/base?a=1"
    )


def test_prefix_goes_after_userinfo() -> None:
    assert (
        add_host_prefix("https://user:pass@example.org", "data.")
        == "https://user:pass@data.example.org"
    )


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "a.b",
        "evil.example/#",
        "a/b",
        "a@b",
        "a:1",
        "-abc",
        "abc-",
        "abc\n",
        "a" * 64,
        "ab c",
        "żółw",
    ],
)
def test_invalid_label_value_is_rejected(value: str | None) -> None:
    with pytest.raises(EndpointError, match="foo is part of the endpoint host"):
        add_host_prefix("https://example.org", "{foo}.", {"foo": value})
