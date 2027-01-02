"""Generated from Smithy shape ``com.amazonaws.customerprofiles#SortAttributeType``."""

from typing import Literal, TypeAlias, cast

SortAttributeType: TypeAlias = Literal[
    "PROFILE",
    "CALCULATED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SortAttributeType) -> str:
    return value


def _deserialize_json(data: str) -> SortAttributeType:
    return cast(SortAttributeType, data)
