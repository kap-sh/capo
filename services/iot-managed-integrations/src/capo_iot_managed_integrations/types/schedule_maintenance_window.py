"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ScheduleMaintenanceWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.duration_in_minutes
    import capo_iot_managed_integrations.types.start_time


class ScheduleMaintenanceWindow(TypedDict, closed=True):
    duration_in_minutes: NotRequired[
        "capo_iot_managed_integrations.types.duration_in_minutes.DurationInMinutes"
    ]
    """<p>Displays the duration of the next maintenance window.</p>"""
    start_time: NotRequired["capo_iot_managed_integrations.types.start_time.StartTime"]
    """<p>Displays the start time of the next maintenance window.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleMaintenanceWindow) -> dict:
    out: dict = {}
    if "duration_in_minutes" in value:
        out["DurationInMinutes"] = value["duration_in_minutes"]
    if "start_time" in value:
        out["StartTime"] = value["start_time"]
    return out


def _deserialize_json(data: dict) -> ScheduleMaintenanceWindow:
    out: ScheduleMaintenanceWindow = {}  # type: ignore[typeddict-item]
    if data.get("DurationInMinutes") is not None:
        out["duration_in_minutes"] = data["DurationInMinutes"]
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    return out
