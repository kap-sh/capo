"""Generated from Smithy shape ``com.amazonaws.neptune#PendingMaintenanceActionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.pending_maintenance_action

PendingMaintenanceActionDetails: TypeAlias = list[
    "capo_neptune.types.pending_maintenance_action.PendingMaintenanceAction"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PendingMaintenanceActionDetails:
    import capo_neptune.types.pending_maintenance_action

    out: PendingMaintenanceActionDetails = []
    for child in el.findall("PendingMaintenanceAction"):
        out.append(
            capo_neptune.types.pending_maintenance_action.deserialize_query(child)
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> PendingMaintenanceActionDetails:
    import capo_neptune.types.pending_maintenance_action

    out: PendingMaintenanceActionDetails = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.pending_maintenance_action.deserialize_query(child)
        )
    return out
