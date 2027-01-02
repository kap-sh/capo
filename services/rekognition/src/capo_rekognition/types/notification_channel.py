"""Generated from Smithy shape ``com.amazonaws.rekognition#NotificationChannel``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.role_arn
    import capo_rekognition.types.sns_topic_arn


class NotificationChannel(TypedDict, closed=True):
    sns_topic_arn: "capo_rekognition.types.sns_topic_arn.SNSTopicArn"
    """<p>The Amazon SNS topic to which Amazon Rekognition posts the completion status.</p>"""
    role_arn: "capo_rekognition.types.role_arn.RoleArn"
    """<p>The ARN of an IAM role that gives Amazon Rekognition publishing permissions to the Amazon SNS topic. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationChannel) -> dict:
    out: dict = {}
    out["SNSTopicArn"] = value["sns_topic_arn"]
    out["RoleArn"] = value["role_arn"]
    return out
