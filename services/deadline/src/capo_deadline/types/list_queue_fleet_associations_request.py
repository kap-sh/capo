"""Generated from Smithy shape ``com.amazonaws.deadline#ListQueueFleetAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_id
    import capo_deadline.types.max_results
    import capo_deadline.types.next_token
    import capo_deadline.types.queue_id


class ListQueueFleetAssociationsRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID for the queue-fleet association list."""
    next_token: NotRequired["capo_deadline.types.next_token.NextToken"]
    """The token for the next set of results, or <code>null</code> to start from the beginning."""
    max_results: NotRequired["capo_deadline.types.max_results.MaxResults"]
    """The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages."""
    queue_id: NotRequired["capo_deadline.types.queue_id.QueueId"]
    """The queue ID for the queue-fleet association list."""
    fleet_id: NotRequired["capo_deadline.types.fleet_id.FleetId"]
    """The fleet ID for the queue-fleet association list."""


# --- restJson1 ser/de ---
def serialize_json(value: ListQueueFleetAssociationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListQueueFleetAssociationsRequest:
    out: ListQueueFleetAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("queueId") is not None:
        out["queue_id"] = data["queueId"]
    if data.get("fleetId") is not None:
        out["fleet_id"] = data["fleetId"]
    return out
