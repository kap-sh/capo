"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListTaskInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.task_instance_summaries


class ListTaskInstancesResponse(TypedDict, closed=True):
    task_instances: NotRequired[
        "capo_mwaa_serverless.types.task_instance_summaries.TaskInstanceSummaries"
    ]
    """<p>A list of task instance summaries for the specified workflow run.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTaskInstancesResponse:
    out: ListTaskInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskInstances") is not None:
        import capo_mwaa_serverless.types.task_instance_summaries

        out["task_instances"] = (
            capo_mwaa_serverless.types.task_instance_summaries._deserialize_aws_json_1_0(
                data["TaskInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
