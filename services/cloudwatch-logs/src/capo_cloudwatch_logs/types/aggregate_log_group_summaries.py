"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AggregateLogGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.aggregate_log_group_summary

AggregateLogGroupSummaries: TypeAlias = list[
    "capo_cloudwatch_logs.types.aggregate_log_group_summary.AggregateLogGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregateLogGroupSummaries:
    import capo_cloudwatch_logs.types.aggregate_log_group_summary

    out: AggregateLogGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.aggregate_log_group_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
