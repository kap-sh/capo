"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetControlListType``."""

from typing import Literal, TypeAlias, cast

SheetControlListType: TypeAlias = Literal[
    "MULTI_SELECT",
    "SINGLE_SELECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SheetControlListType) -> str:
    return value


def _deserialize_json(data: str) -> SheetControlListType:
    return cast(SheetControlListType, data)
