"""Generated from Smithy shape ``com.amazonaws.lightsail#PendingMaintenanceActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.pending_maintenance_action

PendingMaintenanceActionList: TypeAlias = list[
    "capo_lightsail.types.pending_maintenance_action.PendingMaintenanceAction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PendingMaintenanceActionList:
    import capo_lightsail.types.pending_maintenance_action

    out: PendingMaintenanceActionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.pending_maintenance_action._deserialize_aws_json_1_1(
                item
            )
        )
    return out
