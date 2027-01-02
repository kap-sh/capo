"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#ListWorkflowVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.workflow_arn


class ListWorkflowVersionsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of workflow versions to return in a single response.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token you need to use to retrieve the next set of results. This value is returned from a previous call to <code>ListWorkflowVersions</code>.</p>"""
    workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn"
    """<p>The Amazon Resource Name (ARN) of the workflow for which you want to list versions.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListWorkflowVersionsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["WorkflowArn"] = value["workflow_arn"]
    return out
