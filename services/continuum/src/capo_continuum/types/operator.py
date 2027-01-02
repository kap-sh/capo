"""Generated from Smithy shape ``com.amazonaws.continuum#Operator``."""

from typing import Literal, TypeAlias, cast

"""<p>How a condition compares a signal with its value.</p>"""
Operator: TypeAlias = Literal[
    "MATCHES",
    "AT_LEAST",
    "EQUALS",
    "NOT_EQUALS",
    "IN",
    "PRESENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Operator) -> str:
    return value


def _deserialize_json(data: str) -> Operator:
    return cast(Operator, data)
