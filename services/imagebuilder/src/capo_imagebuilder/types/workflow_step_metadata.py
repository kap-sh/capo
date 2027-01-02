"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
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


class WorkflowStepMetadata(TypedDict, closed=True):
    step_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_id.WorkflowStepExecutionId"
    ]
    """<p>A unique identifier for the workflow step, assigned at runtime.</p>"""
    name: NotRequired["capo_imagebuilder.types.workflow_step_name.WorkflowStepName"]
    """<p>The name of the workflow step.</p>"""
    description: NotRequired[
        "capo_imagebuilder.types.workflow_step_description.WorkflowStepDescription"
    ]
    """<p>Description of the workflow step.</p>"""
    action: NotRequired[
        "capo_imagebuilder.types.workflow_step_action.WorkflowStepAction"
    ]
    """<p>The step action name.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_status.WorkflowStepExecutionStatus"
    ]
    """<p>Runtime status for the workflow step.</p>"""
    rollback_status: NotRequired[
        "capo_imagebuilder.types.workflow_step_execution_rollback_status.WorkflowStepExecutionRollbackStatus"
    ]
    """<p>Reports on the rollback status of the step, if applicable.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.workflow_step_message.WorkflowStepMessage"
    ]
    """<p>Detailed output message that the workflow step provides at runtime.</p>"""
    inputs: NotRequired[
        "capo_imagebuilder.types.workflow_step_inputs.WorkflowStepInputs"
    ]
    """<p>Input parameters that Image Builder provides for the workflow step, as a JSON-encoded string.</p>"""
    outputs: NotRequired[
        "capo_imagebuilder.types.workflow_step_outputs.WorkflowStepOutputs"
    ]
    """<p>The output values that the workflow step produced for this runtime instance of the workflow, as a JSON-encoded string. For example, a step that launches an instance outputs the instance ID. If the step failed, this field contains the error message.</p>"""
    start_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the workflow step started.</p>"""
    end_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the workflow step finished.</p>"""
    attempt_number: NotRequired[
        "capo_imagebuilder.types.workflow_step_attempt_count.WorkflowStepAttemptCount"
    ]
    """<p>The current attempt number for the workflow step. The first run is attempt one. The number increases by one for each retry.</p>"""
    max_attempts: NotRequired[
        "capo_imagebuilder.types.workflow_step_attempt_count.WorkflowStepAttemptCount"
    ]
    """<p>The maximum number of attempts allowed for the workflow step, based on the retry configuration in the workflow document. If the step doesn't configure retries, the maximum is one attempt.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowStepMetadata:
    out: WorkflowStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("stepExecutionId") is not None:
        out["step_execution_id"] = data["stepExecutionId"]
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
    if data.get("attemptNumber") is not None:
        out["attempt_number"] = data["attemptNumber"]
    if data.get("maxAttempts") is not None:
        out["max_attempts"] = data["maxAttempts"]
    return out
