"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogStreams``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_stream

LogStreams: TypeAlias = list["capo_cloudwatch_logs.types.log_stream.LogStream"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogStreams:
    import capo_cloudwatch_logs.types.log_stream

    out: LogStreams = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.log_stream._deserialize_aws_json_1_1(item)
        )
    return out
