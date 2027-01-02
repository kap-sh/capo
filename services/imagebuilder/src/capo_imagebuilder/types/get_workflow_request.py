"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetWorkflowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.workflow_version_arn_or_build_version_arn


class GetWorkflowRequest(TypedDict, closed=True):
    workflow_build_version_arn: "capo_imagebuilder.types.workflow_version_arn_or_build_version_arn.WorkflowVersionArnOrBuildVersionArn"
    """<p>The Amazon Resource Name (ARN) of the workflow resource that you want to get. You can specify a build version ARN, or a version ARN with or without wildcards (<code>x</code>) in its version segments. Image Builder resolves version and wildcard ARNs to the most recent matching build version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetWorkflowRequest) -> dict:
    out: dict = {}
    return out
