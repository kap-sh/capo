"""Generated from Smithy shape ``com.amazonaws.m2#MaintenanceSchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.timestamp


class MaintenanceSchedule(TypedDict, closed=True):
    start_time: NotRequired["capo_m2.types.timestamp.Timestamp"]
    """<p>The time the scheduled maintenance is to start.</p>"""
    end_time: NotRequired["capo_m2.types.timestamp.Timestamp"]
    """<p>The time the scheduled maintenance is to end.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MaintenanceSchedule:
    out: MaintenanceSchedule = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        import capo_m2.types.timestamp

        out["start_time"] = capo_m2.types.timestamp._deserialize_json(data["startTime"])
    if data.get("endTime") is not None:
        import capo_m2.types.timestamp

        out["end_time"] = capo_m2.types.timestamp._deserialize_json(data["endTime"])
    return out
