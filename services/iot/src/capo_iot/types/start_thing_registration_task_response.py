"""Generated from Smithy shape ``com.amazonaws.iot#StartThingRegistrationTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.task_id


class StartThingRegistrationTaskResponse(TypedDict, closed=True):
    task_id: NotRequired["capo_iot.types.task_id.TaskId"]
    """<p>The bulk thing provisioning task ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartThingRegistrationTaskResponse:
    out: StartThingRegistrationTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out
