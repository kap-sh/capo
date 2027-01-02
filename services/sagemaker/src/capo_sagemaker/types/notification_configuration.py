"""Generated from Smithy shape ``com.amazonaws.sagemaker#NotificationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.notification_topic_arn


class NotificationConfiguration(TypedDict, closed=True):
    notification_topic_arn: NotRequired[
        "capo_sagemaker.types.notification_topic_arn.NotificationTopicArn"
    ]
    """<p>The ARN for the Amazon SNS topic to which notifications should be published.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationConfiguration) -> dict:
    out: dict = {}
    if "notification_topic_arn" in value:
        out["NotificationTopicArn"] = value["notification_topic_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> NotificationConfiguration:
    out: NotificationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("NotificationTopicArn") is not None:
        out["notification_topic_arn"] = data["NotificationTopicArn"]
    return out
