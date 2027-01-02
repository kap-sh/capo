"""Generated from Smithy shape ``com.amazonaws.docdb#ResourcePendingMaintenanceActions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.pending_maintenance_action_details
    import capo_docdb.types.string


class ResourcePendingMaintenanceActions(TypedDict, closed=True):
    resource_identifier: NotRequired["capo_docdb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource that has pending maintenance actions.</p>"""
    pending_maintenance_action_details: NotRequired[
        "capo_docdb.types.pending_maintenance_action_details.PendingMaintenanceActionDetails"
    ]
    """<p>A list that provides details about the pending maintenance actions for the resource.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourcePendingMaintenanceActions:
    out: ResourcePendingMaintenanceActions = {}  # type: ignore[typeddict-item]
    child_resource_identifier = el.find("ResourceIdentifier")
    if child_resource_identifier is not None:
        out["resource_identifier"] = str(child_resource_identifier.text or "")
    child_pending_maintenance_action_details = el.find(
        "PendingMaintenanceActionDetails"
    )
    if child_pending_maintenance_action_details is not None:
        import capo_docdb.types.pending_maintenance_action_details

        out["pending_maintenance_action_details"] = (
            capo_docdb.types.pending_maintenance_action_details._deserialize_query(
                child_pending_maintenance_action_details
            )
        )
    return out
