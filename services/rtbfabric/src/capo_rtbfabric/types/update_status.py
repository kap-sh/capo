"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateStatus``."""

from typing import Literal, TypeAlias, cast

UpdateStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCESSFUL",
    "FAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateStatus) -> str:
    return value


def _deserialize_json(data: str) -> UpdateStatus:
    return cast(UpdateStatus, data)
