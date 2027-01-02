"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ScheduledQuerySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.scheduled_query_summary

ScheduledQuerySummaryList: TypeAlias = list[
    "capo_cloudwatch_logs.types.scheduled_query_summary.ScheduledQuerySummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScheduledQuerySummaryList:
    import capo_cloudwatch_logs.types.scheduled_query_summary

    out: ScheduledQuerySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.scheduled_query_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
