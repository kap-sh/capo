"""Generated from Smithy shape ``com.amazonaws.quicksight#Status``."""

from typing import Literal, TypeAlias, cast

Status: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Status) -> str:
    return value


def _deserialize_json(data: str) -> Status:
    return cast(Status, data)
