"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnTagList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_tag

ColumnTagList: TypeAlias = list["capo_quicksight.types.column_tag.ColumnTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnTagList) -> list:
    import capo_quicksight.types.column_tag

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnTagList:
    import capo_quicksight.types.column_tag

    out: ColumnTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_tag._deserialize_json(item))
    return out


def _redact_sensitive(value: ColumnTagList) -> list[Any]:
    import capo_quicksight.types.column_tag

    return [capo_quicksight.types.column_tag._redact_sensitive(item) for item in value]
