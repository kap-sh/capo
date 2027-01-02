"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListBacklogTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.task_list


class ListBacklogTasksResponse(TypedDict, closed=True):
    tasks: "capo_devops_agent.types.task_list.TaskList"
    """<p>List of backlog tasks</p>"""
    next_token: NotRequired["str"]
    """<p>Token for retrieving the next page of results, if more results are available</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBacklogTasksResponse:
    out: ListBacklogTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_devops_agent.types.task_list

        out["tasks"] = capo_devops_agent.types.task_list._deserialize_json(
            data["tasks"]
        )
    else:
        out["tasks"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
