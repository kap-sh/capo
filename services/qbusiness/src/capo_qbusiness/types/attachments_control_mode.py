"""Generated from Smithy shape ``com.amazonaws.qbusiness#AttachmentsControlMode``."""

from typing import Literal, TypeAlias, cast

AttachmentsControlMode: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentsControlMode) -> str:
    return value


def _deserialize_json(data: str) -> AttachmentsControlMode:
    return cast(AttachmentsControlMode, data)
