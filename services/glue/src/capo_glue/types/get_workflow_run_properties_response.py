"""Generated from Smithy shape ``com.amazonaws.glue#GetWorkflowRunPropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.workflow_run_properties


class GetWorkflowRunPropertiesResponse(TypedDict, closed=True):
    run_properties: NotRequired[
        "capo_glue.types.workflow_run_properties.WorkflowRunProperties"
    ]
    """<p>The workflow run properties which were set during the specified run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetWorkflowRunPropertiesResponse:
    out: GetWorkflowRunPropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunProperties") is not None:
        import capo_glue.types.workflow_run_properties

        out["run_properties"] = (
            capo_glue.types.workflow_run_properties._deserialize_aws_json_1_1(
                data["RunProperties"]
            )
        )
    return out
