"""Generated from Smithy shape ``com.amazonaws.neptune#PendingMaintenanceActionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.pending_maintenance_actions
    import capo_neptune.types.string


class PendingMaintenanceActionsMessage(TypedDict, closed=True):
    pending_maintenance_actions: NotRequired[
        "capo_neptune.types.pending_maintenance_actions.PendingMaintenanceActions"
    ]
    """<p>A list of the pending maintenance actions for the resource.</p>"""
    marker: NotRequired["capo_neptune.types.string.String"]
    """<p> An optional pagination token provided by a previous <code>DescribePendingMaintenanceActions</code> request. If this parameter is specified, the response includes only records beyond the marker, up to a number of records specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PendingMaintenanceActionsMessage:
    out: PendingMaintenanceActionsMessage = {}  # type: ignore[typeddict-item]
    child_pending_maintenance_actions = el.find("PendingMaintenanceActions")
    if child_pending_maintenance_actions is not None:
        import capo_neptune.types.pending_maintenance_actions

        out["pending_maintenance_actions"] = (
            capo_neptune.types.pending_maintenance_actions._deserialize_query(
                child_pending_maintenance_actions
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
