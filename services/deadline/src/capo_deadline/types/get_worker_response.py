"""Generated from Smithy shape ``com.amazonaws.deadline#GetWorkerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.created_by
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.host_properties_response
    import capo_deadline.types.log_configuration
    import capo_deadline.types.updated_at
    import capo_deadline.types.updated_by
    import capo_deadline.types.worker_id
    import capo_deadline.types.worker_status


class GetWorkerResponse(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID."""
    worker_id: "capo_deadline.types.worker_id.WorkerId"
    """The worker ID."""
    host_properties: NotRequired[
        "capo_deadline.types.host_properties_response.HostPropertiesResponse"
    ]
    """The host properties for the worker."""
    status: "capo_deadline.types.worker_status.WorkerStatus"
    """The status of the worker."""
    log: NotRequired["capo_deadline.types.log_configuration.LogConfiguration"]
    """The logs for the associated worker."""
    created_at: "capo_deadline.types.created_at.CreatedAt"
    """The date and time the resource was created."""
    created_by: "capo_deadline.types.created_by.CreatedBy"
    """The user or system that created this resource."""
    updated_at: NotRequired["capo_deadline.types.updated_at.UpdatedAt"]
    """The date and time the resource was updated."""
    updated_by: NotRequired["capo_deadline.types.updated_by.UpdatedBy"]
    """The user or system that updated this resource."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkerResponse:
    out: GetWorkerResponse = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("fleetId") is not None:
        out["fleet_id"] = data["fleetId"]
    else:
        out["fleet_id"] = ""
    if data.get("workerId") is not None:
        out["worker_id"] = data["workerId"]
    else:
        out["worker_id"] = ""
    if data.get("hostProperties") is not None:
        import capo_deadline.types.host_properties_response

        out["host_properties"] = (
            capo_deadline.types.host_properties_response._deserialize_json(
                data["hostProperties"]
            )
        )
    if data.get("status") is not None:
        import capo_deadline.types.worker_status

        out["status"] = capo_deadline.types.worker_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_deadline.types.worker_status.WorkerStatus", ""
        )
    if data.get("log") is not None:
        import capo_deadline.types.log_configuration

        out["log"] = capo_deadline.types.log_configuration._deserialize_json(
            data["log"]
        )
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("updatedAt") is not None:
        import capo_deadline.types.updated_at

        out["updated_at"] = capo_deadline.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    return out
