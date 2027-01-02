"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainMaintenanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.maintenance_status
    import capo_opensearch.types.maintenance_status_message
    import capo_opensearch.types.maintenance_type
    import capo_opensearch.types.node_id
    import capo_opensearch.types.request_id
    import capo_opensearch.types.update_timestamp


class DomainMaintenanceDetails(TypedDict, closed=True):
    maintenance_id: NotRequired["capo_opensearch.types.request_id.RequestId"]
    """<p>The ID of the requested action.</p>"""
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of the domain.</p>"""
    action: NotRequired["capo_opensearch.types.maintenance_type.MaintenanceType"]
    """<p>The name of the action.</p>"""
    node_id: NotRequired["capo_opensearch.types.node_id.NodeId"]
    """<p>The ID of the data node.</p>"""
    status: NotRequired["capo_opensearch.types.maintenance_status.MaintenanceStatus"]
    """<p>The status of the action.</p>"""
    status_message: NotRequired[
        "capo_opensearch.types.maintenance_status_message.MaintenanceStatusMessage"
    ]
    """<p>The status message for the action.</p>"""
    created_at: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The time at which the action was created.</p>"""
    updated_at: NotRequired["capo_opensearch.types.update_timestamp.UpdateTimestamp"]
    """<p>The time at which the action was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainMaintenanceDetails:
    out: DomainMaintenanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("MaintenanceId") is not None:
        out["maintenance_id"] = data["MaintenanceId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Action") is not None:
        import capo_opensearch.types.maintenance_type

        out["action"] = capo_opensearch.types.maintenance_type._deserialize_json(
            data["Action"]
        )
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("Status") is not None:
        import capo_opensearch.types.maintenance_status

        out["status"] = capo_opensearch.types.maintenance_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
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
