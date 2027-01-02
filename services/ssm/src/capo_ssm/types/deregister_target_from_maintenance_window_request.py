"""Generated from Smithy shape ``com.amazonaws.ssm#DeregisterTargetFromMaintenanceWindowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.boolean
    import capo_ssm.types.maintenance_window_id
    import capo_ssm.types.maintenance_window_target_id


class DeregisterTargetFromMaintenanceWindowRequest(TypedDict, closed=True):
    window_id: "capo_ssm.types.maintenance_window_id.MaintenanceWindowId"
    """<p>The ID of the maintenance window the target should be removed from.</p>"""
    window_target_id: (
        "capo_ssm.types.maintenance_window_target_id.MaintenanceWindowTargetId"
    )
    """<p>The ID of the target definition to remove.</p>"""
    safe: NotRequired["capo_ssm.types.boolean.Boolean"]
    """<p>The system checks if the target is being referenced by a task. If the target is being referenced, the system returns an error and doesn't deregister the target from the maintenance window.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DeregisterTargetFromMaintenanceWindowRequest,
) -> dict:
    out: dict = {}
    out["WindowId"] = value["window_id"]
    out["WindowTargetId"] = value["window_target_id"]
    if "safe" in value:
        out["Safe"] = value["safe"]
    return out
