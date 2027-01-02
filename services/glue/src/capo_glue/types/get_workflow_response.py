"""Generated from Smithy shape ``com.amazonaws.glue#GetWorkflowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.workflow


class GetWorkflowResponse(TypedDict, closed=True):
    workflow: NotRequired["capo_glue.types.workflow.Workflow"]
    """<p>The resource metadata for the workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetWorkflowResponse:
    out: GetWorkflowResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workflow") is not None:
        import capo_glue.types.workflow

        out["workflow"] = capo_glue.types.workflow._deserialize_aws_json_1_1(
            data["Workflow"]
        )
    return out
