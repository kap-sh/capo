"""Generated from Smithy shape ``com.amazonaws.iot#StartDetectMitigationActionsTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_actions_task_id


class StartDetectMitigationActionsTaskResponse(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    ]
    """<p> The unique identifier of the task. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDetectMitigationActionsTaskResponse:
    out: StartDetectMitigationActionsTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    return out
