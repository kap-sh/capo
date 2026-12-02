"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparableNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.comparable_name

ComparableNameList: TypeAlias = list[
    "capo_appmonetization.types.comparable_name.ComparableName"
]


# --- restJson1 ser/de ---
def serialize_json(value: ComparableNameList) -> list:
    return list(value)


def deserialize_json(data: list) -> ComparableNameList:
    return [item for item in data if item is not None]
