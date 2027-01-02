"""Generated from Smithy shape ``com.amazonaws.docdbelastic#ResourcePendingMaintenanceActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb_elastic.types.resource_pending_maintenance_action

ResourcePendingMaintenanceActionList: TypeAlias = list[
    "capo_docdb_elastic.types.resource_pending_maintenance_action.ResourcePendingMaintenanceAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourcePendingMaintenanceActionList:
    import capo_docdb_elastic.types.resource_pending_maintenance_action

    out: ResourcePendingMaintenanceActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_docdb_elastic.types.resource_pending_maintenance_action._deserialize_json(
                item
            )
        )
    return out
