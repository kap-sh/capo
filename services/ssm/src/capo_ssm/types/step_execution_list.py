"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.step_execution

StepExecutionList: TypeAlias = list["capo_ssm.types.step_execution.StepExecution"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StepExecutionList:
    import capo_ssm.types.step_execution

    out: StepExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.step_execution._deserialize_aws_json_1_1(item))
    return out
