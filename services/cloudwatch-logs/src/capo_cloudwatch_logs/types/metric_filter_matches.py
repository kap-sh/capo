"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#MetricFilterMatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.metric_filter_match_record

MetricFilterMatches: TypeAlias = list[
    "capo_cloudwatch_logs.types.metric_filter_match_record.MetricFilterMatchRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricFilterMatches:
    import capo_cloudwatch_logs.types.metric_filter_match_record

    out: MetricFilterMatches = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.metric_filter_match_record._deserialize_aws_json_1_1(
                item
            )
        )
    return out
