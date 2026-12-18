"""Generated from Smithy shape ``com.amazonaws.outposts#CancelCapacityTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_id
    import capo_outposts.types.outpost_identifier


class CancelCapacityTaskInput(TypedDict, closed=True):
    capacity_task_id: "capo_outposts.types.capacity_task_id.CapacityTaskId"
    """<p>ID of the capacity task that you want to cancel.</p>"""
    outpost_identifier: "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    """<p>ID or ARN of the Outpost associated with the capacity task that you want to cancel.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelCapacityTaskInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelCapacityTaskInput:
    out: CancelCapacityTaskInput = {}  # type: ignore[typeddict-item]
    if data.get("CapacityTaskId") is not None:
        out["capacity_task_id"] = data["CapacityTaskId"]
    else:
        out["capacity_task_id"] = ""
    if data.get("OutpostIdentifier") is not None:
        out["outpost_identifier"] = data["OutpostIdentifier"]
    else:
        out["outpost_identifier"] = ""
    return out
