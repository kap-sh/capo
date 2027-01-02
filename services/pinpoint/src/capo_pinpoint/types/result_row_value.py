"""Generated from Smithy shape ``com.amazonaws.pinpoint#ResultRowValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class ResultRowValue(TypedDict, closed=True):
    key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The friendly name of the metric whose value is specified by the Value property.</p>"""
    type: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The data type of the value specified by the Value property.</p>"""
    value: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>In a Values object, the value for the metric that the query retrieved data for. In a GroupedBys object, the value for the field that was used to group data in a result set that contains multiple results (Values objects).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResultRowValue:
    out: ResultRowValue = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
