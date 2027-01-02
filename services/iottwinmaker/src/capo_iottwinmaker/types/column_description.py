"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ColumnDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.column_name
    import capo_iottwinmaker.types.column_type


class ColumnDescription(TypedDict, closed=True):
    name: NotRequired["capo_iottwinmaker.types.column_name.ColumnName"]
    """<p>The name of the column description.</p>"""
    type: NotRequired["capo_iottwinmaker.types.column_type.ColumnType"]
    """<p>The type of the column description.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ColumnDescription:
    out: ColumnDescription = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    return out
