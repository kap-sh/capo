"""Generated from Smithy shape ``com.amazonaws.iot#DescribeThingRegistrationTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.task_id


class DescribeThingRegistrationTaskRequest(TypedDict, closed=True):
    task_id: "capo_iot.types.task_id.TaskId"
    """<p>The task ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeThingRegistrationTaskRequest) -> dict:
    out: dict = {}
    return out
