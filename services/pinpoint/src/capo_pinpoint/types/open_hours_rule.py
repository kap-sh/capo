"""Generated from Smithy shape ``com.amazonaws.pinpoint#OpenHoursRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class OpenHoursRule(TypedDict, closed=True):
    start_time: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The start of the scheduled time, in ISO 8601 format, when the channel can send messages.</p>"""
    end_time: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The end of the scheduled time, in ISO 8601 format, when the channel can't send messages.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OpenHoursRule) -> dict:
    out: dict = {}
    if "start_time" in value:
        out["StartTime"] = value["start_time"]
    if "end_time" in value:
        out["EndTime"] = value["end_time"]
    return out


def _deserialize_json(data: dict) -> OpenHoursRule:
    out: OpenHoursRule = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    if data.get("EndTime") is not None:
        out["end_time"] = data["EndTime"]
    return out
