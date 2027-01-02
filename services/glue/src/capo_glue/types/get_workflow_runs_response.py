"""Generated from Smithy shape ``com.amazonaws.glue#GetWorkflowRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.workflow_runs


class GetWorkflowRunsResponse(TypedDict, closed=True):
    runs: NotRequired["capo_glue.types.workflow_runs.WorkflowRuns"]
    """<p>A list of workflow run metadata objects.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all requested workflow runs have been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetWorkflowRunsResponse:
    out: GetWorkflowRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Runs") is not None:
        import capo_glue.types.workflow_runs

        out["runs"] = capo_glue.types.workflow_runs._deserialize_aws_json_1_1(
            data["Runs"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
