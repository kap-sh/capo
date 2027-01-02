"""Generated from Smithy shape ``com.amazonaws.databrew#ColumnSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.column_name


class ColumnSelector(TypedDict, closed=True):
    regex: NotRequired["capo_databrew.types.column_name.ColumnName"]
    """<p>A regular expression for selecting a column from a dataset.</p>"""
    name: NotRequired["capo_databrew.types.column_name.ColumnName"]
    """<p>The name of a column from a dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnSelector) -> dict:
    out: dict = {}
    if "regex" in value:
        out["Regex"] = value["regex"]
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> ColumnSelector:
    out: ColumnSelector = {}  # type: ignore[typeddict-item]
    if data.get("Regex") is not None:
        out["regex"] = data["Regex"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
