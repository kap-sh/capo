"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ColumnInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.column_type
    import capo_iotsitewise.types.string


class ColumnInfo(TypedDict, closed=True):
    name: NotRequired["capo_iotsitewise.types.string.String"]
    """<p>The name of the column description.</p>"""
    type: NotRequired["capo_iotsitewise.types.column_type.ColumnType"]
    """<p>The type of the column description.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ColumnInfo:
    out: ColumnInfo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_iotsitewise.types.column_type

        out["type"] = capo_iotsitewise.types.column_type._deserialize_json(data["type"])
    return out
