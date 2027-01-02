"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListWorkflowRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.workflow_run_summaries


class ListWorkflowRunsResponse(TypedDict, closed=True):
    workflow_runs: NotRequired[
        "capo_mwaa_serverless.types.workflow_run_summaries.WorkflowRunSummaries"
    ]
    """<p>A list of workflow run summaries for the specified workflow.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListWorkflowRunsResponse:
    out: ListWorkflowRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkflowRuns") is not None:
        import capo_mwaa_serverless.types.workflow_run_summaries

        out["workflow_runs"] = (
            capo_mwaa_serverless.types.workflow_run_summaries._deserialize_aws_json_1_0(
                data["WorkflowRuns"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
