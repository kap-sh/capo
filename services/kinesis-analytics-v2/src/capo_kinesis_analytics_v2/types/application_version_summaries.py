"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_version_summary

ApplicationVersionSummaries: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.application_version_summary.ApplicationVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationVersionSummaries:
    import capo_kinesis_analytics_v2.types.application_version_summary

    out: ApplicationVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.application_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
