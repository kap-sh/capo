"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IntermediateTableColumn``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.column_name
    import capo_cleanrooms.types.intermediate_table_column_type_string


class IntermediateTableColumn(TypedDict, closed=True):
    name: "capo_cleanrooms.types.column_name.ColumnName"
    """<p>The name of the column.</p>"""
    type: "capo_cleanrooms.types.intermediate_table_column_type_string.IntermediateTableColumnTypeString"
    """<p>The data type of the column.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IntermediateTableColumn) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["type"] = value["type"]
    return out
