"""Generated from Smithy shape ``com.amazonaws.outposts#ListCapacityTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.capacity_task_list
    import capo_outposts.types.token


class ListCapacityTasksOutput(TypedDict, closed=True):
    capacity_tasks: NotRequired[
        "capo_outposts.types.capacity_task_list.CapacityTaskList"
    ]
    """<p>Lists all the capacity tasks.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCapacityTasksOutput:
    out: ListCapacityTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("CapacityTasks") is not None:
        import capo_outposts.types.capacity_task_list

        out["capacity_tasks"] = (
            capo_outposts.types.capacity_task_list._deserialize_json(
                data["CapacityTasks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
