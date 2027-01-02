"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnTagNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_tag_name

ColumnTagNames: TypeAlias = list["capo_quicksight.types.column_tag_name.ColumnTagName"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnTagNames) -> list:
    import capo_quicksight.types.column_tag_name

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_tag_name._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnTagNames:
    import capo_quicksight.types.column_tag_name

    out: ColumnTagNames = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_tag_name._deserialize_json(item))
    return out
