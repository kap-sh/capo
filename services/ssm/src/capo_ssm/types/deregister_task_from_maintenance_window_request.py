"""Generated from Smithy shape ``com.amazonaws.ssm#DeregisterTaskFromMaintenanceWindowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_id
    import capo_ssm.types.maintenance_window_task_id


class DeregisterTaskFromMaintenanceWindowRequest(TypedDict, closed=True):
    window_id: "capo_ssm.types.maintenance_window_id.MaintenanceWindowId"
    """<p>The ID of the maintenance window the task should be removed from.</p>"""
    window_task_id: "capo_ssm.types.maintenance_window_task_id.MaintenanceWindowTaskId"
    """<p>The ID of the task to remove from the maintenance window.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeregisterTaskFromMaintenanceWindowRequest) -> dict:
    out: dict = {}
    out["WindowId"] = value["window_id"]
    out["WindowTaskId"] = value["window_task_id"]
    return out
