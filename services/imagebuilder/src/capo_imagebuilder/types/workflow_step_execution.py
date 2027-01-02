"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowStepExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.workflow_build_version_arn
    import capo_imagebuilder.types.workflow_execution_id
    import capo_imagebuilder.types.workflow_step_action
    import capo_imagebuilder.types.workflow_step_execution_id
    import capo_imagebuilder.types.workflow_step_name


class WorkflowStepExecution(TypedDict, closed=True):
    step_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_id.WorkflowStepExecutionId"
    ]
    """<p>Uniquely identifies the workflow step that ran for the associated image build version.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image build version that ran the workflow.</p>"""
    workflow_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_execution_id.WorkflowExecutionId"
    ]
    """<p>Uniquely identifies the runtime instance of the workflow that contains the workflow step that ran for the associated image build version.</p>"""
    workflow_build_version_arn: NotRequired[
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the workflow resource that ran.</p>"""
    name: NotRequired["capo_imagebuilder.types.workflow_step_name.WorkflowStepName"]
    """<p>The name of the workflow step.</p>"""
    action: NotRequired[
        "capo_imagebuilder.types.workflow_step_action.WorkflowStepAction"
    ]
    """<p>The name of the step action.</p>"""
    start_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the workflow step started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowStepExecution:
    out: WorkflowStepExecution = {}  # type: ignore[typeddict-item]
    if data.get("stepExecutionId") is not None:
        out["step_execution_id"] = data["stepExecutionId"]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("workflowExecutionId") is not None:
        out["workflow_execution_id"] = data["workflowExecutionId"]
    if data.get("workflowBuildVersionArn") is not None:
        out["workflow_build_version_arn"] = data["workflowBuildVersionArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    return out
