"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListWorkflowVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.workflow_version_summaries


class ListWorkflowVersionsResponse(TypedDict, closed=True):
    workflow_versions: NotRequired[
        "capo_mwaa_serverless.types.workflow_version_summaries.WorkflowVersionSummaries"
    ]
    """<p>A list of workflow version summaries for the specified workflow.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token you need to use to retrieve the next set of results. This value is null if there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListWorkflowVersionsResponse:
    out: ListWorkflowVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkflowVersions") is not None:
        import capo_mwaa_serverless.types.workflow_version_summaries

        out["workflow_versions"] = (
            capo_mwaa_serverless.types.workflow_version_summaries._deserialize_aws_json_1_0(
                data["WorkflowVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
