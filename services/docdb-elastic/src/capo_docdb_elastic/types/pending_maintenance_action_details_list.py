"""Generated from Smithy shape ``com.amazonaws.docdbelastic#PendingMaintenanceActionDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb_elastic.types.pending_maintenance_action_details

PendingMaintenanceActionDetailsList: TypeAlias = list[
    "capo_docdb_elastic.types.pending_maintenance_action_details.PendingMaintenanceActionDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PendingMaintenanceActionDetailsList:
    import capo_docdb_elastic.types.pending_maintenance_action_details

    out: PendingMaintenanceActionDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_docdb_elastic.types.pending_maintenance_action_details._deserialize_json(
                item
            )
        )
    return out
