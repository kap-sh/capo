"""Generated from Smithy shape ``com.amazonaws.kafka#FindingSeverity``."""

from typing import Literal, TypeAlias, cast

"""<p>The severity level of an assessment finding.</p>"""
FindingSeverity: TypeAlias = Literal[
    "ERROR",
    "WARNING",
    "INFO",
]


# --- restJson1 ser/de ---
def serialize_json(value: FindingSeverity) -> str:
    return value


def deserialize_json(data: str) -> FindingSeverity:
    return cast(FindingSeverity, data)
