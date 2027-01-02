"""Generated from Smithy shape ``com.amazonaws.support#SupportedHour``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.end_time
    import capo_support.types.start_time


class SupportedHour(TypedDict, closed=True):
    start_time: NotRequired["capo_support.types.start_time.StartTime"]
    """<p> Start Time. RFC 3339 format <code>'HH:mm:ss.SSS'</code>. </p>"""
    end_time: NotRequired["capo_support.types.end_time.EndTime"]
    """<p> End Time. RFC 3339 format <code>'HH:mm:ss.SSS'</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SupportedHour:
    out: SupportedHour = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("endTime") is not None:
        out["end_time"] = data["endTime"]
    return out
