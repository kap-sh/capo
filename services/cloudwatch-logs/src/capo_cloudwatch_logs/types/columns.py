"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Columns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.column

Columns: TypeAlias = list["capo_cloudwatch_logs.types.column.Column"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Columns) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Columns:
    return [item for item in data if item is not None]
