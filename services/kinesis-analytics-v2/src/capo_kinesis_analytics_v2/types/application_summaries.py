"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_summary

ApplicationSummaries: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.application_summary.ApplicationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationSummaries:
    import capo_kinesis_analytics_v2.types.application_summary

    out: ApplicationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.application_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
