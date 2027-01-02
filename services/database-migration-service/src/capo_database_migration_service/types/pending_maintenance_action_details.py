"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#PendingMaintenanceActionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.pending_maintenance_action

PendingMaintenanceActionDetails: TypeAlias = list[
    "capo_database_migration_service.types.pending_maintenance_action.PendingMaintenanceAction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PendingMaintenanceActionDetails:
    import capo_database_migration_service.types.pending_maintenance_action

    out: PendingMaintenanceActionDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.pending_maintenance_action._deserialize_aws_json_1_1(
                item
            )
        )
    return out
