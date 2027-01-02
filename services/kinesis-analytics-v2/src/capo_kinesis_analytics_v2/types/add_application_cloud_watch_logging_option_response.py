"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationCloudWatchLoggingOptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_descriptions
    import capo_kinesis_analytics_v2.types.operation_id
    import capo_kinesis_analytics_v2.types.resource_arn


class AddApplicationCloudWatchLoggingOptionResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    ]
    """<p>The application's ARN.</p>"""
    application_version_id: NotRequired[
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    ]
    """<p>The new version ID of the SQL-based Kinesis Data Analytics application. Kinesis Data Analytics updates the <code>ApplicationVersionId</code> each time you change the CloudWatch logging options. </p>"""
    cloud_watch_logging_option_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.cloud_watch_logging_option_descriptions.CloudWatchLoggingOptionDescriptions"
    ]
    """<p>The descriptions of the current CloudWatch logging options for the SQL-based Kinesis Data Analytics application.</p>"""
    operation_id: NotRequired[
        "capo_kinesis_analytics_v2.types.operation_id.OperationId"
    ]
    """<p>The operation ID that can be used to track the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AddApplicationCloudWatchLoggingOptionResponse:
    out: AddApplicationCloudWatchLoggingOptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationARN") is not None:
        out["application_arn"] = data["ApplicationARN"]
    if data.get("ApplicationVersionId") is not None:
        out["application_version_id"] = data["ApplicationVersionId"]
    if data.get("CloudWatchLoggingOptionDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_descriptions

        out["cloud_watch_logging_option_descriptions"] = (
            capo_kinesis_analytics_v2.types.cloud_watch_logging_option_descriptions._deserialize_aws_json_1_1(
                data["CloudWatchLoggingOptionDescriptions"]
            )
        )
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out
