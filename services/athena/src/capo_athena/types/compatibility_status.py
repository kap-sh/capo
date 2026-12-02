"""Generated from Smithy shape ``com.amazonaws.athena#CompatibilityStatus``."""

from typing import Literal, TypeAlias, cast

CompatibilityStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: CompatibilityStatus) -> str:
    return value


def deserialize_json(data: str) -> CompatibilityStatus:
    return cast(CompatibilityStatus, data)
