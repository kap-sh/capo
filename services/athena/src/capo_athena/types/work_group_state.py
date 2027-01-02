"""Generated from Smithy shape ``com.amazonaws.athena#WorkGroupState``."""

from typing import Literal, TypeAlias, cast

WorkGroupState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkGroupState) -> str:
    return value


def _deserialize_json(data: str) -> WorkGroupState:
    return cast(WorkGroupState, data)
