"""Generated from Smithy shape ``com.amazonaws.deadline#CreateQueueFleetAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.queue_id


class CreateQueueFleetAssociationRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The ID of the farm that the queue and fleet belong to."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQueueFleetAssociationRequest) -> dict:
    out: dict = {}
    out["queueId"] = value["queue_id"]
    out["fleetId"] = value["fleet_id"]
    return out
