"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#CancelTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.task_id


class CancelTaskInput(TypedDict, closed=True):
    task_id: "capo_snow_device_management.types.task_id.TaskId"
    """<p>The ID of the task that you are attempting to cancel. You can retrieve a task ID by using the <code>ListTasks</code> operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelTaskInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> CancelTaskInput:
    out: CancelTaskInput = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    return out
