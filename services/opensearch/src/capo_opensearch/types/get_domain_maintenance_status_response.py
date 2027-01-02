"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDomainMaintenanceStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.maintenance_status
    import capo_opensearch.types.maintenance_status_message
    import capo_opensearch.types.maintenance_type
    import capo_opensearch.types.node_id
    import capo_opensearch.types.update_timestamp


class GetDomainMaintenanceStatusResponse(TypedDict, closed=True):
    status: NotRequired["capo_opensearch.types.maintenance_status.MaintenanceStatus"]
    """<p>The status of the maintenance action.</p>"""
    status_message: NotRequired[
        "capo_opensearch.types.maintenance_status_message.MaintenanceStatusMessage"
    ]
    """<p>The status message of the maintenance action.</p>"""
    node_id: NotRequired["capo_opensearch.types.node_id.NodeId"]
    """<p>The node ID of the maintenance action.</p>"""
    action: NotRequired["capo_opensearch.types.maintenance_type.MaintenanceType"]
    """<p>The action name.</p>"""
    created_at: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The time at which the action was created.</p>"""
    updated_at: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The time at which the action was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDomainMaintenanceStatusResponse:
    out: GetDomainMaintenanceStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_opensearch.types.maintenance_status

        out["status"] = capo_opensearch.types.maintenance_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("Action") is not None:
        import capo_opensearch.types.maintenance_type

        out["action"] = capo_opensearch.types.maintenance_type._deserialize_json(
            data["Action"]
        )
    if data.get("CreatedAt") is not None:
        import capo_opensearch.types.update_timestamp

        out["created_at"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_opensearch.types.update_timestamp

        out["updated_at"] = capo_opensearch.types.update_timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
