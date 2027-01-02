"""Generated from Smithy shape ``com.amazonaws.imagebuilder#SendWorkflowStepActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.client_token
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.workflow_step_execution_id


class SendWorkflowStepActionResponse(TypedDict, closed=True):
    step_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_id.WorkflowStepExecutionId"
    ]
    """<p>The unique identifier for the workflow step that received the action, as specified in the request.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image build version that received the action request.</p>"""
    client_token: NotRequired["capo_imagebuilder.types.client_token.ClientToken"]
    """<p>The client token that uniquely identifies the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendWorkflowStepActionResponse:
    out: SendWorkflowStepActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("stepExecutionId") is not None:
        out["step_execution_id"] = data["stepExecutionId"]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
