"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#ListBatchLoadTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.batch_load_task_list
    import capo_timestream_write.types.string


class ListBatchLoadTasksResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_timestream_write.types.string.String"]
    """<p>A token to specify where to start paginating. Provide the next ListBatchLoadTasksRequest.</p>"""
    batch_load_tasks: NotRequired[
        "capo_timestream_write.types.batch_load_task_list.BatchLoadTaskList"
    ]
    """<p>A list of batch load task details.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBatchLoadTasksResponse:
    out: ListBatchLoadTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BatchLoadTasks") is not None:
        import capo_timestream_write.types.batch_load_task_list

        out["batch_load_tasks"] = (
            capo_timestream_write.types.batch_load_task_list._deserialize_aws_json_1_0(
                data["BatchLoadTasks"]
            )
        )
    return out
