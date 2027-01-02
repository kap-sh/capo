"""Generated from Smithy shape ``com.amazonaws.neptune#ApplyPendingMaintenanceActionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.resource_pending_maintenance_actions


class ApplyPendingMaintenanceActionResult(TypedDict, closed=True):
    resource_pending_maintenance_actions: NotRequired[
        "capo_neptune.types.resource_pending_maintenance_actions.ResourcePendingMaintenanceActions"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ApplyPendingMaintenanceActionResult:
    out: ApplyPendingMaintenanceActionResult = {}  # type: ignore[typeddict-item]
    child_resource_pending_maintenance_actions = el.find(
        "ResourcePendingMaintenanceActions"
    )
    if child_resource_pending_maintenance_actions is not None:
        import capo_neptune.types.resource_pending_maintenance_actions

        out["resource_pending_maintenance_actions"] = (
            capo_neptune.types.resource_pending_maintenance_actions._deserialize_query(
                child_resource_pending_maintenance_actions
            )
        )
    return out
