"""Writes policies to JSON and reads them back.

Nothing is validated here: the types say what a policy is, and AWS checks it.
"""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import unquote

from ._types import Policy, PolicyLike, Statement


def policy_to_json(policy: PolicyLike, *, indent: int | None = None) -> str:
    """The JSON string AWS takes, on one line unless ``indent`` is set.

    Args:
        policy: The policy, in the shape of its JSON. A single value can be
            given without a list, and a condition value as a number or Boolean.
        indent: How far to indent each level, for a policy people will read.
    """
    separators = (",", ":") if indent is None else None
    return json.dumps(policy, indent=indent, separators=separators)


def policy_from_json(document: str) -> Policy:
    """Read a policy that AWS returned or that was written by hand.

    The URL-encoded policies that IAM returns are decoded first. A single value
    becomes a list of one, and a condition value a string. A policy without a
    ``Version`` gets ``2008-10-17``, the one AWS applies to it.

    The document is not validated, so it has to be a policy.

    Args:
        document: The policy's JSON.
    """
    # JSON never starts with a percent sign, so this is not a guess.
    if document.lstrip().startswith("%"):
        document = unquote(document)
    # Numbers stay as they were written: an account ID, or a condition value.
    policy = json.loads(document, parse_int=str, parse_float=str)
    policy.setdefault("Version", "2008-10-17")
    policy["Statement"] = [_statement(item) for item in _list(policy["Statement"])]
    return policy


def _statement(statement: dict[str, Any]) -> Statement:
    """The statement with a list wherever its type has one."""
    result: Any = dict(statement)
    for name in ("Action", "NotAction", "Resource", "NotResource"):
        if name in result:
            result[name] = _list(result[name])
    for name in ("Principal", "NotPrincipal"):
        if name in result and result[name] != "*":
            result[name] = {kind: _list(ids) for kind, ids in result[name].items()}
    if "Condition" in result:
        result["Condition"] = {
            operator: {
                key: [_condition_value(value) for value in _list(values)]
                for key, values in keys.items()
            }
            for operator, keys in result["Condition"].items()
        }
    return result


def _condition_value(value: str | bool) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return value


def _list(value: Any) -> list[Any]:
    """A list as it is, and anything else as a list of one."""
    return value if isinstance(value, list) else [value]
