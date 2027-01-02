"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ExecutionStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.execution_status

ExecutionStatusList: TypeAlias = list[
    "capo_cloudwatch_logs.types.execution_status.ExecutionStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecutionStatusList) -> list:
    import capo_cloudwatch_logs.types.execution_status

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.execution_status._serialize_aws_json_1_1(item)
        )
    return out
