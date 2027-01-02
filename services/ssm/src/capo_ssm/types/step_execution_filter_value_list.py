"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecutionFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.step_execution_filter_value

StepExecutionFilterValueList: TypeAlias = list[
    "capo_ssm.types.step_execution_filter_value.StepExecutionFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepExecutionFilterValueList) -> list:
    return list(value)
