"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomActionColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_identifier

CustomActionColumnList: TypeAlias = list[
    "capo_quicksight.types.column_identifier.ColumnIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomActionColumnList) -> list:
    import capo_quicksight.types.column_identifier

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_identifier._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CustomActionColumnList:
    import capo_quicksight.types.column_identifier

    out: CustomActionColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_identifier._deserialize_json(item))
    return out
