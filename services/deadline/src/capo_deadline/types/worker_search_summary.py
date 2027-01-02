"""Generated from Smithy shape ``com.amazonaws.deadline#WorkerSearchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.created_by
    import capo_deadline.types.fleet_id
    import capo_deadline.types.host_properties_response
    import capo_deadline.types.updated_at
    import capo_deadline.types.updated_by
    import capo_deadline.types.worker_id
    import capo_deadline.types.worker_status


class WorkerSearchSummary(TypedDict, closed=True):
    fleet_id: NotRequired["capo_deadline.types.fleet_id.FleetId"]
    """The fleet ID."""
    worker_id: NotRequired["capo_deadline.types.worker_id.WorkerId"]
    """The worker ID."""
    status: NotRequired["capo_deadline.types.worker_status.WorkerStatus"]
    """The status of the worker search."""
    host_properties: NotRequired[
        "capo_deadline.types.host_properties_response.HostPropertiesResponse"
    ]
    """Provides the Amazon EC2 instance properties of the worker host."""
    created_by: NotRequired["capo_deadline.types.created_by.CreatedBy"]
    """The user or system that created this resource."""
    created_at: NotRequired["capo_deadline.types.created_at.CreatedAt"]
    """The date and time the resource was created."""
    updated_by: NotRequired["capo_deadline.types.updated_by.UpdatedBy"]
    """The user or system that updated this resource."""
    updated_at: NotRequired["capo_deadline.types.updated_at.UpdatedAt"]
    """The date and time the resource was updated."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkerSearchSummary:
    out: WorkerSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("fleetId") is not None:
        out["fleet_id"] = data["fleetId"]
    if data.get("workerId") is not None:
        out["worker_id"] = data["workerId"]
    if data.get("status") is not None:
        import capo_deadline.types.worker_status

        out["status"] = capo_deadline.types.worker_status._deserialize_json(
            data["status"]
        )
    if data.get("hostProperties") is not None:
        import capo_deadline.types.host_properties_response

        out["host_properties"] = (
            capo_deadline.types.host_properties_response._deserialize_json(
                data["hostProperties"]
            )
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("updatedAt") is not None:
        import capo_deadline.types.updated_at

        out["updated_at"] = capo_deadline.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    return out
