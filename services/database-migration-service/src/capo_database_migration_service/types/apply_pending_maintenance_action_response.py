"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ApplyPendingMaintenanceActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.resource_pending_maintenance_actions


class ApplyPendingMaintenanceActionResponse(TypedDict, closed=True):
    resource_pending_maintenance_actions: NotRequired[
        "capo_database_migration_service.types.resource_pending_maintenance_actions.ResourcePendingMaintenanceActions"
    ]
    """<p>The DMS resource that the pending maintenance action will be applied to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplyPendingMaintenanceActionResponse:
    out: ApplyPendingMaintenanceActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourcePendingMaintenanceActions") is not None:
        import capo_database_migration_service.types.resource_pending_maintenance_actions

        out["resource_pending_maintenance_actions"] = (
            capo_database_migration_service.types.resource_pending_maintenance_actions._deserialize_aws_json_1_1(
                data["ResourcePendingMaintenanceActions"]
            )
        )
    return out
