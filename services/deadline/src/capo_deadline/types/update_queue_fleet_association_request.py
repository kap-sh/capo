"""Generated from Smithy shape ``com.amazonaws.deadline#UpdateQueueFleetAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.update_queue_fleet_association_status


class UpdateQueueFleetAssociationRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID to update."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID to update."""
    fleet_id: "capo_deadline.types.fleet_id.FleetId"
    """The fleet ID to update."""
    status: "capo_deadline.types.update_queue_fleet_association_status.UpdateQueueFleetAssociationStatus"
    """The status to update."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQueueFleetAssociationRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.update_queue_fleet_association_status

    out["status"] = (
        capo_deadline.types.update_queue_fleet_association_status._serialize_json(
            value["status"]
        )
    )
    return out
