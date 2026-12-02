"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ArgList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.string_1_128

ArgList: TypeAlias = list["capo_cloudextensions.types.string_1_128.String_1_128"]


# --- restJson1 ser/de ---
def serialize_json(value: ArgList) -> list:
    return list(value)


def deserialize_json(data: list) -> ArgList:
    return [item for item in data if item is not None]
