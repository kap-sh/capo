"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetBacklogTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.task


class GetBacklogTaskResponse(TypedDict, closed=True):
    task: "capo_devops_agent.types.task.Task"
    """<p>The requested task object</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBacklogTaskResponse:
    out: GetBacklogTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("task") is not None:
        import capo_devops_agent.types.task

        out["task"] = capo_devops_agent.types.task._deserialize_json(data["task"])
    else:
        raise DeserializationError("GetBacklogTaskResponse.task required")
    return out
