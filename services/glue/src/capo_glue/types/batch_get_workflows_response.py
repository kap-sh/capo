"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.workflow_names
    import capo_glue.types.workflows


class BatchGetWorkflowsResponse(TypedDict, closed=True):
    workflows: NotRequired["capo_glue.types.workflows.Workflows"]
    """<p>A list of workflow resource metadata.</p>"""
    missing_workflows: NotRequired["capo_glue.types.workflow_names.WorkflowNames"]
    """<p>A list of names of workflows not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetWorkflowsResponse:
    out: BatchGetWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workflows") is not None:
        import capo_glue.types.workflows

        out["workflows"] = capo_glue.types.workflows._deserialize_aws_json_1_1(
            data["Workflows"]
        )
    if data.get("MissingWorkflows") is not None:
        import capo_glue.types.workflow_names

        out["missing_workflows"] = (
            capo_glue.types.workflow_names._deserialize_aws_json_1_1(
                data["MissingWorkflows"]
            )
        )
    return out
