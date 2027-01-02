"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteWorkflowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_build_version_arn


class DeleteWorkflowRequest(TypedDict, closed=True):
    workflow_build_version_arn: (
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    )
    """<p>The Amazon Resource Name (ARN) of the workflow resource to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWorkflowRequest) -> dict:
    out: dict = {}
    return out
