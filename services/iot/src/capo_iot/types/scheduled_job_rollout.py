"""Generated from Smithy shape ``com.amazonaws.iot#ScheduledJobRollout``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.string_date_time


class ScheduledJobRollout(TypedDict, closed=True):
    start_time: NotRequired["capo_iot.types.string_date_time.StringDateTime"]
    """<p>Displays the start times of the next seven maintenance window occurrences.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduledJobRollout:
    out: ScheduledJobRollout = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    return out
