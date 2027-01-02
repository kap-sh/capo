"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#InputLogEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.input_log_event

InputLogEvents: TypeAlias = list[
    "capo_cloudwatch_logs.types.input_log_event.InputLogEvent"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputLogEvents) -> list:
    import capo_cloudwatch_logs.types.input_log_event

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.input_log_event._serialize_aws_json_1_1(item)
        )
    return out
