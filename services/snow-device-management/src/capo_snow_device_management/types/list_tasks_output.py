"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.next_token
    import capo_snow_device_management.types.task_summary_list


class ListTasksOutput(TypedDict, closed=True):
    tasks: NotRequired[
        "capo_snow_device_management.types.task_summary_list.TaskSummaryList"
    ]
    """<p>A list of task structures containing details about each task.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of tasks.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTasksOutput:
    out: ListTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_snow_device_management.types.task_summary_list

        out["tasks"] = (
            capo_snow_device_management.types.task_summary_list._deserialize_json(
                data["tasks"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
