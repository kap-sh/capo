"""Generated from Smithy shape ``com.amazonaws.pinpoint#QuietTime``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class QuietTime(TypedDict, closed=True):
    end: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The specific time when quiet time ends. This value has to use 24-hour notation and be in HH:MM format, where HH is the hour (with a leading zero, if applicable) and MM is the minutes. For example, use 02:30 to represent 2:30 AM, or 14:30 to represent 2:30 PM.</p>"""
    start: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The specific time when quiet time begins. This value has to use 24-hour notation and be in HH:MM format, where HH is the hour (with a leading zero, if applicable) and MM is the minutes. For example, use 02:30 to represent 2:30 AM, or 14:30 to represent 2:30 PM.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuietTime) -> dict:
    out: dict = {}
    if "end" in value:
        out["End"] = value["end"]
    if "start" in value:
        out["Start"] = value["start"]
    return out


def _deserialize_json(data: dict) -> QuietTime:
    out: QuietTime = {}  # type: ignore[typeddict-item]
    if data.get("End") is not None:
        out["end"] = data["End"]
    if data.get("Start") is not None:
        out["start"] = data["Start"]
    return out
