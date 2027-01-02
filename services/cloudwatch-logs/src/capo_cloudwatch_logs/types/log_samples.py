"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogSamples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_event

LogSamples: TypeAlias = list["capo_cloudwatch_logs.types.log_event.LogEvent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogSamples:
    import capo_cloudwatch_logs.types.log_event

    out: LogSamples = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch_logs.types.log_event._deserialize_aws_json_1_1(item))
    return out
