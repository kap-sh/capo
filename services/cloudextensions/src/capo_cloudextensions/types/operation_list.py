"""Generated from Smithy shape ``com.amazonaws.cloudextensions#OperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.string_1_128

OperationList: TypeAlias = list["capo_cloudextensions.types.string_1_128.String_1_128"]


# --- restJson1 ser/de ---
def serialize_json(value: OperationList) -> list:
    return list(value)


def deserialize_json(data: list) -> OperationList:
    return [item for item in data if item is not None]
