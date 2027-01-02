"""Generated from Smithy shape ``com.amazonaws.quicksight#SelectedFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.field_id

SelectedFieldList: TypeAlias = list["capo_quicksight.types.field_id.FieldId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SelectedFieldList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SelectedFieldList:
    return [item for item in data if item is not None]
