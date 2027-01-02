"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ScheduledQueryLogGroupIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifier

ScheduledQueryLogGroupIdentifiers: TypeAlias = list[
    "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScheduledQueryLogGroupIdentifiers) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ScheduledQueryLogGroupIdentifiers:
    return [item for item in data if item is not None]
