"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#AddApplicationCloudWatchLoggingOptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_name
    import capo_kinesis_analytics.types.application_version_id
    import capo_kinesis_analytics.types.cloud_watch_logging_option


class AddApplicationCloudWatchLoggingOptionRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics.types.application_name.ApplicationName"
    """<p>The Kinesis Analytics application name.</p>"""
    current_application_version_id: (
        "capo_kinesis_analytics.types.application_version_id.ApplicationVersionId"
    )
    """<p>The version ID of the Kinesis Analytics application.</p>"""
    cloud_watch_logging_option: "capo_kinesis_analytics.types.cloud_watch_logging_option.CloudWatchLoggingOption"
    """<p>Provides the CloudWatch log stream Amazon Resource Name (ARN) and the IAM role ARN. Note: To write application messages to CloudWatch, the IAM role that is used must have the <code>PutLogEvents</code> policy action enabled.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: AddApplicationCloudWatchLoggingOptionRequest,
) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["CurrentApplicationVersionId"] = value["current_application_version_id"]
    import capo_kinesis_analytics.types.cloud_watch_logging_option

    out["CloudWatchLoggingOption"] = (
        capo_kinesis_analytics.types.cloud_watch_logging_option._serialize_aws_json_1_1(
            value["cloud_watch_logging_option"]
        )
    )
    return out
