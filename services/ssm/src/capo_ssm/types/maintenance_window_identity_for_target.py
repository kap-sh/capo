"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowIdentityForTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_id
    import capo_ssm.types.maintenance_window_name


class MaintenanceWindowIdentityForTarget(TypedDict, closed=True):
    window_id: NotRequired["capo_ssm.types.maintenance_window_id.MaintenanceWindowId"]
    """<p>The ID of the maintenance window.</p>"""
    name: NotRequired["capo_ssm.types.maintenance_window_name.MaintenanceWindowName"]
    """<p>The name of the maintenance window.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MaintenanceWindowIdentityForTarget:
    out: MaintenanceWindowIdentityForTarget = {}  # type: ignore[typeddict-item]
    if data.get("WindowId") is not None:
        out["window_id"] = data["WindowId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
