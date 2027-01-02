"""Generated from Smithy shape ``com.amazonaws.omics#ListRunTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.task_list
    import capo_omics.types.task_list_token


class ListRunTasksResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.task_list.TaskList"]
    """<p>A list of tasks.</p>"""
    next_token: NotRequired["capo_omics.types.task_list_token.TaskListToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRunTasksResponse:
    out: ListRunTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.task_list

        out["items"] = capo_omics.types.task_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
