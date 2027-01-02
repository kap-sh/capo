"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group

LogGroups: TypeAlias = list["capo_cloudwatch_logs.types.log_group.LogGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogGroups:
    import capo_cloudwatch_logs.types.log_group

    out: LogGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch_logs.types.log_group._deserialize_aws_json_1_1(item))
    return out
