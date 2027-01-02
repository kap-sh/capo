"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeFieldIndexesLogGroupIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifier

DescribeFieldIndexesLogGroupIdentifiers: TypeAlias = list[
    "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFieldIndexesLogGroupIdentifiers) -> list:
    return list(value)
