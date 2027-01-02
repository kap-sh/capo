"""Generated from Smithy shape ``com.amazonaws.transfer#ExecutionStepResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.execution_error
    import capo_transfer.types.step_result_outputs_json
    import capo_transfer.types.workflow_step_type


class ExecutionStepResult(TypedDict, closed=True):
    step_type: NotRequired["capo_transfer.types.workflow_step_type.WorkflowStepType"]
    """<p>One of the available step types.</p> <ul> <li> <p> <b> <code>COPY</code> </b> - Copy the file to another location.</p> </li> <li> <p> <b> <code>CUSTOM</code> </b> - Perform a custom step with an Lambda function target.</p> </li> <li> <p> <b> <code>DECRYPT</code> </b> - Decrypt a file that was encrypted before it was uploaded.</p> </li> <li> <p> <b> <code>DELETE</code> </b> - Delete the file.</p> </li> <li> <p> <b> <code>TAG</code> </b> - Add a tag to the file.</p> </li> </ul>"""
    outputs: NotRequired[
        "capo_transfer.types.step_result_outputs_json.StepResultOutputsJson"
    ]
    """<p>The values for the key/value pair applied as a tag to the file. Only applicable if the step type is <code>TAG</code>.</p>"""
    error: NotRequired["capo_transfer.types.execution_error.ExecutionError"]
    """<p>Specifies the details for an error, if it occurred during execution of the specified workflow step.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionStepResult:
    out: ExecutionStepResult = {}  # type: ignore[typeddict-item]
    if data.get("StepType") is not None:
        import capo_transfer.types.workflow_step_type

        out["step_type"] = (
            capo_transfer.types.workflow_step_type._deserialize_aws_json_1_1(
                data["StepType"]
            )
        )
    if data.get("Outputs") is not None:
        out["outputs"] = data["Outputs"]
    if data.get("Error") is not None:
        import capo_transfer.types.execution_error

        out["error"] = capo_transfer.types.execution_error._deserialize_aws_json_1_1(
            data["Error"]
        )
    return out
