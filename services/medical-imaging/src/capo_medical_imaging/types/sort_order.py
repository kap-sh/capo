"""Generated from Smithy shape ``com.amazonaws.medicalimaging#SortOrder``."""

from typing import Literal, TypeAlias, cast

SortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortOrder) -> str:
    return value


def _deserialize_json(data: str) -> SortOrder:
    return cast(SortOrder, data)
