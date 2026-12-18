"""Generated from Smithy shape ``com.amazonaws.outposts#ListBlockingInstancesForCapacityTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_id
    import capo_outposts.types.max_results1000
    import capo_outposts.types.outpost_identifier
    import capo_outposts.types.token


class ListBlockingInstancesForCapacityTaskInput(TypedDict, closed=True):
    outpost_identifier: "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    """<p>The ID or ARN of the Outpost associated with the specified capacity task.</p>"""
    capacity_task_id: "capo_outposts.types.capacity_task_id.CapacityTaskId"
    """<p>The ID of the capacity task.</p>"""
    max_results: NotRequired["capo_outposts.types.max_results1000.MaxResults1000"]
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def serialize_json(value: ListBlockingInstancesForCapacityTaskInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListBlockingInstancesForCapacityTaskInput:
    out: ListBlockingInstancesForCapacityTaskInput = {}  # type: ignore[typeddict-item]
    if data.get("OutpostIdentifier") is not None:
        out["outpost_identifier"] = data["OutpostIdentifier"]
    else:
        out["outpost_identifier"] = ""
    if data.get("CapacityTaskId") is not None:
        out["capacity_task_id"] = data["CapacityTaskId"]
    else:
        out["capacity_task_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
