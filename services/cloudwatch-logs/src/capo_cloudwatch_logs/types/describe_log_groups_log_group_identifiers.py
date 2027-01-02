"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeLogGroupsLogGroupIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifier

DescribeLogGroupsLogGroupIdentifiers: TypeAlias = list[
    "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeLogGroupsLogGroupIdentifiers) -> list:
    return list(value)
