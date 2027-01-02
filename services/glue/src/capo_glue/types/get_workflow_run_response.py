"""Generated from Smithy shape ``com.amazonaws.glue#GetWorkflowRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.workflow_run


class GetWorkflowRunResponse(TypedDict, closed=True):
    run: NotRequired["capo_glue.types.workflow_run.WorkflowRun"]
    """<p>The requested workflow run metadata.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetWorkflowRunResponse:
    out: GetWorkflowRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("Run") is not None:
        import capo_glue.types.workflow_run

        out["run"] = capo_glue.types.workflow_run._deserialize_aws_json_1_1(data["Run"])
    return out
