"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CloudWatchLoggingOptionDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_description

CloudWatchLoggingOptionDescriptions: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.cloud_watch_logging_option_description.CloudWatchLoggingOptionDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CloudWatchLoggingOptionDescriptions:
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_description

    out: CloudWatchLoggingOptionDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.cloud_watch_logging_option_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
