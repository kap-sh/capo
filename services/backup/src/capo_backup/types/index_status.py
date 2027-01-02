"""Generated from Smithy shape ``com.amazonaws.backup#IndexStatus``."""

from typing import Literal, TypeAlias, cast

IndexStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "FAILED",
    "DELETING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IndexStatus) -> str:
    return value


def _deserialize_json(data: str) -> IndexStatus:
    return cast(IndexStatus, data)
