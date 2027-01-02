"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#Column``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.generic_string


class Column(TypedDict, closed=True):
    name: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The column name.</p>"""
    type: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The kind of data a column stores.</p>"""
    description: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The description for a column.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Column:
    out: Column = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
