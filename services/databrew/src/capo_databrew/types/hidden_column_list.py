"""Generated from Smithy shape ``com.amazonaws.databrew#HiddenColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.column_name

HiddenColumnList: TypeAlias = list["capo_databrew.types.column_name.ColumnName"]


# --- restJson1 ser/de ---
def _serialize_json(value: HiddenColumnList) -> list:
    return list(value)
