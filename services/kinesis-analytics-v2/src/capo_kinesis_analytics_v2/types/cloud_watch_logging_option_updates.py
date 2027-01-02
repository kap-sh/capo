"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CloudWatchLoggingOptionUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_update

CloudWatchLoggingOptionUpdates: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.cloud_watch_logging_option_update.CloudWatchLoggingOptionUpdate"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudWatchLoggingOptionUpdates) -> list:
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_update

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.cloud_watch_logging_option_update._serialize_aws_json_1_1(
                item
            )
        )
    return out
