"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ScheduledQueryRunSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.scheduled_query_run_summary

ScheduledQueryRunSummaryList: TypeAlias = list[
    "capo_timestream_query.types.scheduled_query_run_summary.ScheduledQueryRunSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ScheduledQueryRunSummaryList:
    import capo_timestream_query.types.scheduled_query_run_summary

    out: ScheduledQueryRunSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_query.types.scheduled_query_run_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
