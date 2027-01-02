"""Generated from Smithy shape ``com.amazonaws.securityhub#GroupByValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class GroupByValue(TypedDict, closed=True):
    field_value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The value of the field by which findings are grouped.</p>"""
    count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings for a specific <code>FieldValue</code> and <code>GroupByField</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupByValue:
    out: GroupByValue = {}  # type: ignore[typeddict-item]
    if data.get("FieldValue") is not None:
        out["field_value"] = data["FieldValue"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    return out
