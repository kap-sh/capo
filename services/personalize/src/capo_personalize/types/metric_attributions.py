"""Generated from Smithy shape ``com.amazonaws.personalize#MetricAttributions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.metric_attribution_summary

MetricAttributions: TypeAlias = list[
    "capo_personalize.types.metric_attribution_summary.MetricAttributionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MetricAttributions:
    import capo_personalize.types.metric_attribution_summary

    out: MetricAttributions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.metric_attribution_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
