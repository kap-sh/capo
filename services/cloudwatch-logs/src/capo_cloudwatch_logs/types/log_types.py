"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_type

LogTypes: TypeAlias = list["capo_cloudwatch_logs.types.log_type.LogType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LogTypes) -> list:
    return list(value)
