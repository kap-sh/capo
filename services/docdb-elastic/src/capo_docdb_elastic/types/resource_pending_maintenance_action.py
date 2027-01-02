"""Generated from Smithy shape ``com.amazonaws.docdbelastic#ResourcePendingMaintenanceAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_docdb_elastic.types.pending_maintenance_action_details_list


class ResourcePendingMaintenanceAction(TypedDict, closed=True):
    resource_arn: NotRequired["str"]
    """<p>The Amazon DocumentDB Amazon Resource Name (ARN) of the resource to which the pending maintenance action applies.</p>"""
    pending_maintenance_action_details: NotRequired[
        "capo_docdb_elastic.types.pending_maintenance_action_details_list.PendingMaintenanceActionDetailsList"
    ]
    """<p>Provides information about a pending maintenance action for a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcePendingMaintenanceAction:
    out: ResourcePendingMaintenanceAction = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("pendingMaintenanceActionDetails") is not None:
        import capo_docdb_elastic.types.pending_maintenance_action_details_list

        out["pending_maintenance_action_details"] = (
            capo_docdb_elastic.types.pending_maintenance_action_details_list._deserialize_json(
                data["pendingMaintenanceActionDetails"]
            )
        )
    return out
