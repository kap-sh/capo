"""Generated from Smithy shape ``com.amazonaws.guardduty#ContinuousScanDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.timestamp


class ContinuousScanDetails(TypedDict, closed=True):
    start_time: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp representing the start of the time range to scan. Reserved for internal use.</p>"""
    end_time: "capo_guardduty.types.timestamp.Timestamp"
    """<p>The timestamp representing the end of the time range to scan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContinuousScanDetails) -> dict:
    out: dict = {}
    if "start_time" in value:
        import capo_guardduty.types.timestamp

        out["startTime"] = capo_guardduty.types.timestamp._serialize_json(
            value["start_time"]
        )
    import capo_guardduty.types.timestamp

    out["endTime"] = capo_guardduty.types.timestamp._serialize_json(value["end_time"])
    return out
