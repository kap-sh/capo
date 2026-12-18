"""Generated from Smithy shape ``com.amazonaws.deadline#AssumeQueueRoleForWorkerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.worker_id


class AssumeQueueRoleForWorkerRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the worker assuming the queue role."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID of the worker assuming the queue role."""
    worker_id: "capo_deadline.types.worker_id.WorkerId"
    """The worker ID of the worker assuming the queue role."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID of the worker assuming the queue role."""


# --- restJson1 ser/de ---
def serialize_json(value: AssumeQueueRoleForWorkerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AssumeQueueRoleForWorkerRequest:
    out: AssumeQueueRoleForWorkerRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("queueId") is not None:
        out["queue_id"] = data["queueId"]
    else:
        out["queue_id"] = ""
    return out
