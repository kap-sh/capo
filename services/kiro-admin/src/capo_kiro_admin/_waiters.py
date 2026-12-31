"""Runtime helpers for generated ``wait_until_*`` methods."""

from __future__ import annotations

from typing import Any


def path_matches(value: Any, comparator: str, expected: str) -> bool:
    """Whether ``value``, the result of an acceptor's JMESPath path, satisfies a Smithy ``PathComparator``."""
    if comparator == "stringEquals":
        return value == expected
    if comparator == "booleanEquals":
        return value is (expected == "true")
    if not isinstance(value, list):
        return False
    if comparator == "allStringEquals":
        return bool(value) and all(item == expected for item in value)
    return expected in value
