"""Generated from Smithy shape ``com.amazonaws.quicksight#FieldOrderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.field_id

FieldOrderList: TypeAlias = list["capo_quicksight.types.field_id.FieldId"]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldOrderList) -> list:
    return list(value)


def _deserialize_json(data: list) -> FieldOrderList:
    return [item for item in data if item is not None]
