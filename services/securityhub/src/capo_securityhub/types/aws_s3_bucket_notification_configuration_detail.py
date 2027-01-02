"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketNotificationConfigurationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_s3_bucket_notification_configuration_events
    import capo_securityhub.types.aws_s3_bucket_notification_configuration_filter
    import capo_securityhub.types.non_empty_string


class AwsS3BucketNotificationConfigurationDetail(TypedDict, closed=True):
    events: NotRequired[
        "capo_securityhub.types.aws_s3_bucket_notification_configuration_events.AwsS3BucketNotificationConfigurationEvents"
    ]
    """<p>The list of events that trigger a notification.</p>"""
    filter: NotRequired[
        "capo_securityhub.types.aws_s3_bucket_notification_configuration_filter.AwsS3BucketNotificationConfigurationFilter"
    ]
    """<p>The filters that determine which S3 buckets generate notifications.</p>"""
    destination: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the Lambda function, Amazon SQS queue, or Amazon SNS topic that generates the notification.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Indicates the type of notification. Notifications can be generated using Lambda functions, Amazon SQS queues, or Amazon SNS topics, with corresponding valid values as follows:</p> <ul> <li> <p> <code>LambdaConfiguration</code> </p> </li> <li> <p> <code>QueueConfiguration</code> </p> </li> <li> <p> <code>TopicConfiguration</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketNotificationConfigurationDetail) -> dict:
    out: dict = {}
    if "events" in value:
        import capo_securityhub.types.aws_s3_bucket_notification_configuration_events

        out["Events"] = (
            capo_securityhub.types.aws_s3_bucket_notification_configuration_events._serialize_json(
                value["events"]
            )
        )
    if "filter" in value:
        import capo_securityhub.types.aws_s3_bucket_notification_configuration_filter

        out["Filter"] = (
            capo_securityhub.types.aws_s3_bucket_notification_configuration_filter._serialize_json(
                value["filter"]
            )
        )
    if "destination" in value:
        out["Destination"] = value["destination"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsS3BucketNotificationConfigurationDetail:
    out: AwsS3BucketNotificationConfigurationDetail = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_securityhub.types.aws_s3_bucket_notification_configuration_events

        out["events"] = (
            capo_securityhub.types.aws_s3_bucket_notification_configuration_events._deserialize_json(
                data["Events"]
            )
        )
    if data.get("Filter") is not None:
        import capo_securityhub.types.aws_s3_bucket_notification_configuration_filter

        out["filter"] = (
            capo_securityhub.types.aws_s3_bucket_notification_configuration_filter._deserialize_json(
                data["Filter"]
            )
        )
    if data.get("Destination") is not None:
        out["destination"] = data["Destination"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
