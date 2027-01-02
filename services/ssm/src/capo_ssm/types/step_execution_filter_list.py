"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecutionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.step_execution_filter

StepExecutionFilterList: TypeAlias = list[
    "capo_ssm.types.step_execution_filter.StepExecutionFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepExecutionFilterList) -> list:
    import capo_ssm.types.step_execution_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.step_execution_filter._serialize_aws_json_1_1(item))
    return out
