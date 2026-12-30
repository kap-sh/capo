"""Generated from Smithy shape ``com.amazonaws.neptune#PendingMaintenanceActions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.resource_pending_maintenance_actions

PendingMaintenanceActions: TypeAlias = list[
    "capo_neptune.types.resource_pending_maintenance_actions.ResourcePendingMaintenanceActions"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PendingMaintenanceActions:
    import capo_neptune.types.resource_pending_maintenance_actions

    out: PendingMaintenanceActions = []
    for child in el.findall("ResourcePendingMaintenanceActions"):
        out.append(
            capo_neptune.types.resource_pending_maintenance_actions.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> PendingMaintenanceActions:
    import capo_neptune.types.resource_pending_maintenance_actions

    out: PendingMaintenanceActions = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.resource_pending_maintenance_actions.deserialize_query(
                child
            )
        )
    return out
