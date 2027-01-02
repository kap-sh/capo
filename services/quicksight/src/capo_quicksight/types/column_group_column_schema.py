"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnGroupColumnSchema``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.string


class ColumnGroupColumnSchema(TypedDict, closed=True):
    name: NotRequired["capo_quicksight.types.string.String"]
    """<p>The name of the column group's column schema.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnGroupColumnSchema) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> ColumnGroupColumnSchema:
    out: ColumnGroupColumnSchema = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
