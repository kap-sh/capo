"""Generated from Smithy shape ``com.amazonaws.cloudextensions#StringEnumList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.string_1_16

StringEnumList: TypeAlias = list["capo_cloudextensions.types.string_1_16.String_1_16"]


# --- restJson1 ser/de ---
def serialize_json(value: StringEnumList) -> list:
    return list(value)


def deserialize_json(data: list) -> StringEnumList:
    return [item for item in data if item is not None]
