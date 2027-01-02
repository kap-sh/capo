"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#Status``."""

from typing import Literal, TypeAlias, cast

Status: TypeAlias = Literal[
    "Closed",
    "Open",
    "All",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Status) -> str:
    return value


def _deserialize_json(data: str) -> Status:
    return cast(Status, data)
