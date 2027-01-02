"""Generated from Smithy shape ``com.amazonaws.acm#LifecycleManagement``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.lifecycle_management_status


class LifecycleManagement(TypedDict, closed=True):
    status: "capo_acm.types.lifecycle_management_status.LifecycleManagementStatus"
    """ENABLED turns Certificate actions for organizations on. DISABLED turns them off."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LifecycleManagement) -> dict:
    out: dict = {}
    import capo_acm.types.lifecycle_management_status

    out["Status"] = capo_acm.types.lifecycle_management_status._serialize_aws_json_1_1(
        value["status"]
    )
    return out
