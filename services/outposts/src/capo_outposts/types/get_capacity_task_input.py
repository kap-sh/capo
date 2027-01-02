"""Generated from Smithy shape ``com.amazonaws.outposts#GetCapacityTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_id
    import capo_outposts.types.outpost_identifier


class GetCapacityTaskInput(TypedDict, closed=True):
    capacity_task_id: "capo_outposts.types.capacity_task_id.CapacityTaskId"
    """<p>ID of the capacity task.</p>"""
    outpost_identifier: "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    """<p>ID or ARN of the Outpost associated with the specified capacity task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCapacityTaskInput) -> dict:
    out: dict = {}
    return out
