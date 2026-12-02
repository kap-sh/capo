"""Generated from Smithy shape ``com.amazonaws.cloudextensions#PathList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.string_1_255

PathList: TypeAlias = list["capo_cloudextensions.types.string_1_255.String_1_255"]


# --- restJson1 ser/de ---
def serialize_json(value: PathList) -> list:
    return list(value)


def deserialize_json(data: list) -> PathList:
    return [item for item in data if item is not None]
