"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#TestEventMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.event_message

TestEventMessages: TypeAlias = list[
    "capo_cloudwatch_logs.types.event_message.EventMessage"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TestEventMessages) -> list:
    return list(value)
