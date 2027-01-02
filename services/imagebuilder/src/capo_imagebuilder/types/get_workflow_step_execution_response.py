"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetWorkflowStepExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.workflow_build_version_arn
    import capo_imagebuilder.types.workflow_execution_id
    import capo_imagebuilder.types.workflow_step_action
    import capo_imagebuilder.types.workflow_step_attempt_count
    import capo_imagebuilder.types.workflow_step_description
    import capo_imagebuilder.types.workflow_step_execution_id
    import capo_imagebuilder.types.workflow_step_execution_rollback_status
    import capo_imagebuilder.types.workflow_step_execution_status
    import capo_imagebuilder.types.workflow_step_inputs
    import capo_imagebuilder.types.workflow_step_message
    import capo_imagebuilder.types.workflow_step_name
    import capo_imagebuilder.types.workflow_step_outputs
    import capo_imagebuilder.types.workflow_step_timeout_seconds_integer


class GetWorkflowStepExecutionResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    step_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_id.WorkflowStepExecutionId"
    ]
    """<p>The unique identifier for the runtime instance of the workflow step that you specified in the request.</p>"""
    workflow_build_version_arn: NotRequired[
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines this workflow step.</p>"""
    workflow_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_execution_id.WorkflowExecutionId"
    ]
    """<p>The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the workflow step.</p>"""
    name: NotRequired["capo_imagebuilder.types.workflow_step_name.WorkflowStepName"]
    """<p>The name of the specified runtime instance of the workflow step.</p>"""
    description: NotRequired[
        "capo_imagebuilder.types.workflow_step_description.WorkflowStepDescription"
    ]
    """<p>Describes the specified workflow step.</p>"""
    action: NotRequired[
        "capo_imagebuilder.types.workflow_step_action.WorkflowStepAction"
    ]
    """<p>The name of the action that the specified step performs.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_status.WorkflowStepExecutionStatus"
    ]
    """<p>The current status for the specified runtime instance of the workflow step.</p>"""
    rollback_status: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_rollback_status.WorkflowStepExecutionRollbackStatus"
    ]
    """<p>Reports on the rollback status of the specified runtime instance of the workflow step, if applicable. Rollback runs when the workflow execution fails, and undoes the work that completed steps performed.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.workflow_step_message.WorkflowStepMessage"
    ]
    """<p>The output message from the specified runtime instance of the workflow step, if applicable.</p>"""
    inputs: NotRequired[
        "capo_imagebuilder.types.workflow_step_inputs.WorkflowStepInputs"
    ]
    """<p>Input parameters that Image Builder provided for the specified runtime instance of the workflow step, as a JSON-encoded string.</p>"""
    outputs: NotRequired[
        "capo_imagebuilder.types.workflow_step_outputs.WorkflowStepOutputs"
    ]
    """<p>The output values that the specified runtime instance of the workflow step produced, as a JSON-encoded string. For example, a step that launches an instance outputs the instance ID. If the step failed, this field contains the error message.</p>"""
    start_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the specified runtime instance of the workflow step started.</p>"""
    end_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the specified runtime instance of the workflow step finished.</p>"""
    on_failure: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The action that the workflow takes if this step fails, as configured in the workflow document. <code>Abort</code> fails the workflow and rolls back completed steps. <code>Continue</code> proceeds to the next step. If the step doesn't set a value, it defaults to <code>Abort</code>.</p>"""
    timeout_seconds: NotRequired[
        "capo_imagebuilder.types.workflow_step_timeout_seconds_integer.WorkflowStepTimeoutSecondsInteger"
    ]
    """<p>The maximum duration in seconds for this step to complete its action. If the workflow document doesn't set a timeout for the step, Image Builder applies the default timeout for the step's action. This field returns that value.</p>"""
    attempt_number: NotRequired[
        "capo_imagebuilder.types.workflow_step_attempt_count.WorkflowStepAttemptCount"
    ]
    """<p>The current attempt number for the specified runtime instance of the workflow step. The first run is attempt one. The number increases by one for each retry.</p>"""
    max_attempts: NotRequired[
        "capo_imagebuilder.types.workflow_step_attempt_count.WorkflowStepAttemptCount"
    ]
    """<p>The maximum number of attempts allowed for the specified runtime instance of the workflow step, based on the retry configuration in the workflow document. If the step doesn't configure retries, the maximum is one attempt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkflowStepExecutionResponse:
    out: GetWorkflowStepExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("stepExecutionId") is not None:
        out["step_execution_id"] = data["stepExecutionId"]
    if data.get("workflowBuildVersionArn") is not None:
        out["workflow_build_version_arn"] = data["workflowBuildVersionArn"]
    if data.get("workflowExecutionId") is not None:
        out["workflow_execution_id"] = data["workflowExecutionId"]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("status") is not None:
        import capo_imagebuilder.types.workflow_step_execution_status

        out["status"] = (
            capo_imagebuilder.types.workflow_step_execution_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("rollbackStatus") is not None:
        import capo_imagebuilder.types.workflow_step_execution_rollback_status

        out["rollback_status"] = (
            capo_imagebuilder.types.workflow_step_execution_rollback_status._deserialize_json(
                data["rollbackStatus"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("inputs") is not None:
        out["inputs"] = data["inputs"]
    if data.get("outputs") is not None:
        out["outputs"] = data["outputs"]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("endTime") is not None:
        out["end_time"] = data["endTime"]
    if data.get("onFailure") is not None:
        out["on_failure"] = data["onFailure"]
    if data.get("timeoutSeconds") is not None:
        out["timeout_seconds"] = data["timeoutSeconds"]
    if data.get("attemptNumber") is not None:
        out["attempt_number"] = data["attemptNumber"]
    if data.get("maxAttempts") is not None:
        out["max_attempts"] = data["maxAttempts"]
    return out
