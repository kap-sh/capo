"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeDataRepositoryTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_task_filters
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.task_ids


class DescribeDataRepositoryTasksRequest(TypedDict, closed=True):
    task_ids: NotRequired["capo_fsx.types.task_ids.TaskIds"]
    """<p>(Optional) IDs of the tasks whose descriptions you want to retrieve (String).</p>"""
    filters: NotRequired[
        "capo_fsx.types.data_repository_task_filters.DataRepositoryTaskFilters"
    ]
    """<p>(Optional) You can use filters to narrow the <code>DescribeDataRepositoryTasks</code> response to include just tasks for specific file systems, or tasks in a specific lifecycle state.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDataRepositoryTasksRequest) -> dict:
    out: dict = {}
    if "task_ids" in value:
        import capo_fsx.types.task_ids

        out["TaskIds"] = capo_fsx.types.task_ids._serialize_aws_json_1_1(
            value["task_ids"]
        )
    if "filters" in value:
        import capo_fsx.types.data_repository_task_filters

        out["Filters"] = (
            capo_fsx.types.data_repository_task_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
