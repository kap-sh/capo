"""Generated from Smithy shape ``com.amazonaws.ssm#ScheduledWindowExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_id
    import capo_ssm.types.maintenance_window_name
    import capo_ssm.types.maintenance_window_string_date_time


class ScheduledWindowExecution(TypedDict, closed=True):
    window_id: NotRequired["capo_ssm.types.maintenance_window_id.MaintenanceWindowId"]
    """<p>The ID of the maintenance window to be run.</p>"""
    name: NotRequired["capo_ssm.types.maintenance_window_name.MaintenanceWindowName"]
    """<p>The name of the maintenance window to be run.</p>"""
    execution_time: NotRequired[
        "capo_ssm.types.maintenance_window_string_date_time.MaintenanceWindowStringDateTime"
    ]
    """<p>The time, in ISO-8601 Extended format, that the maintenance window is scheduled to be run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ScheduledWindowExecution:
    out: ScheduledWindowExecution = {}  # type: ignore[typeddict-item]
    if data.get("WindowId") is not None:
        out["window_id"] = data["WindowId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ExecutionTime") is not None:
        out["execution_time"] = data["ExecutionTime"]
    return out
