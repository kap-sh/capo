"""Tests for the runtime helpers of generated ``wait_until_*`` methods."""

from __future__ import annotations

from typing import Any

import pytest

from capo_license_manager_linux_subscriptions._waiters import path_matches


@pytest.mark.parametrize(
    ("value", "comparator", "expected", "matches"),
    [
        ("ACTIVE", "stringEquals", "ACTIVE", True),
        ("CREATING", "stringEquals", "ACTIVE", False),
        (None, "stringEquals", "ACTIVE", False),
        (["ACTIVE"], "stringEquals", "ACTIVE", False),
        (True, "booleanEquals", "true", True),
        (False, "booleanEquals", "false", True),
        (False, "booleanEquals", "true", False),
        (None, "booleanEquals", "false", False),
        ("true", "booleanEquals", "true", False),
        (["running", "running"], "allStringEquals", "running", True),
        (["running", "pending"], "allStringEquals", "running", False),
        ([], "allStringEquals", "running", False),
        ("running", "allStringEquals", "running", False),
        (None, "allStringEquals", "running", False),
        (["pending", "running"], "anyStringEquals", "running", True),
        (["pending"], "anyStringEquals", "running", False),
        ([], "anyStringEquals", "running", False),
        ("running", "anyStringEquals", "run", False),
        (None, "anyStringEquals", "running", False),
    ],
)
def test_path_matches(
    value: Any, comparator: str, expected: str, matches: bool
) -> None:
    assert path_matches(value, comparator, expected) is matches
