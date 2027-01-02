"""Generated from Smithy shape ``com.amazonaws.pinpoint#ClosedDaysRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class ClosedDaysRule(TypedDict, closed=True):
    name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name of the closed day rule.</p>"""
    start_date_time: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>Start DateTime ISO 8601 format</p>"""
    end_date_time: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>End DateTime ISO 8601 format</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClosedDaysRule) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "start_date_time" in value:
        out["StartDateTime"] = value["start_date_time"]
    if "end_date_time" in value:
        out["EndDateTime"] = value["end_date_time"]
    return out


def _deserialize_json(data: dict) -> ClosedDaysRule:
    out: ClosedDaysRule = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("StartDateTime") is not None:
        out["start_date_time"] = data["StartDateTime"]
    if data.get("EndDateTime") is not None:
        out["end_date_time"] = data["EndDateTime"]
    return out
