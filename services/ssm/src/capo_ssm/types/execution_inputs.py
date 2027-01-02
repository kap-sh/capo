"""Generated from Smithy shape ``com.amazonaws.ssm#ExecutionInputs``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ssm.errors import SerializationError
from capo_ssm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ssm.types.automation_execution_inputs


class ExecutionInputsAutomationMember(TypedDict, closed=True):
    Automation: "capo_ssm.types.automation_execution_inputs.AutomationExecutionInputs"


ExecutionInputs: TypeAlias = ExecutionInputsAutomationMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecutionInputs) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ExecutionInputs: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Automation" in value:
        import capo_ssm.types.automation_execution_inputs

        return {
            "Automation": capo_ssm.types.automation_execution_inputs._serialize_aws_json_1_1(
                value["Automation"]
            )
        }
    else:
        raise SerializationError("ExecutionInputs: no variant present")
