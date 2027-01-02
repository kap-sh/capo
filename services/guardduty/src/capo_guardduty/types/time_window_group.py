"""Generated from Smithy shape ``com.amazonaws.guardduty#TimeWindowGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.timestamp


class TimeWindowGroup(TypedDict, closed=True):
    start_time: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the time window starts.</p>"""
    end_time: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the time window ends.</p>"""
    finding_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The number of findings in the time window.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimeWindowGroup:
    out: TimeWindowGroup = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        import capo_guardduty.types.timestamp

        out["start_time"] = capo_guardduty.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_guardduty.types.timestamp

        out["end_time"] = capo_guardduty.types.timestamp._deserialize_json(
            data["endTime"]
        )
    if data.get("findingCount") is not None:
        out["finding_count"] = data["findingCount"]
    return out
