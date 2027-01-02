"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.workflow_summaries


class ListWorkflowsResponse(TypedDict, closed=True):
    workflows: "capo_mwaa_serverless.types.workflow_summaries.WorkflowSummaries"
    """<p>A list of workflow summaries for all workflows in your account.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workflows") is not None:
        import capo_mwaa_serverless.types.workflow_summaries

        out["workflows"] = (
            capo_mwaa_serverless.types.workflow_summaries._deserialize_aws_json_1_0(
                data["Workflows"]
            )
        )
    else:
        out["workflows"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
