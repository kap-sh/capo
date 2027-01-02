"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeDataRepositoryTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_tasks
    import capo_fsx.types.next_token


class DescribeDataRepositoryTasksResponse(TypedDict, closed=True):
    data_repository_tasks: NotRequired[
        "capo_fsx.types.data_repository_tasks.DataRepositoryTasks"
    ]
    """<p>The collection of data repository task descriptions returned.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataRepositoryTasksResponse:
    out: DescribeDataRepositoryTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataRepositoryTasks") is not None:
        import capo_fsx.types.data_repository_tasks

        out["data_repository_tasks"] = (
            capo_fsx.types.data_repository_tasks._deserialize_aws_json_1_1(
                data["DataRepositoryTasks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
