"""Generated from Smithy shape ``com.amazonaws.finspacedata#PartitionColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.string_value_length1to255

PartitionColumnList: TypeAlias = list[
    "capo_finspace_data.types.string_value_length1to255.StringValueLength1to255"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PartitionColumnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PartitionColumnList:
    return [item for item in data if item is not None]
