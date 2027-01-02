"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#KinesisFirehoseDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.string


class KinesisFirehoseDestination(TypedDict, closed=True):
    delivery_stream_arn: NotRequired["capo_pinpoint_sms_voice.types.string.String"]
    """The Amazon Resource Name (ARN) of an IAM role that can write data to an Amazon Kinesis Data Firehose stream."""
    iam_role_arn: NotRequired["capo_pinpoint_sms_voice.types.string.String"]
    """The Amazon Resource Name (ARN) of the Amazon Kinesis Data Firehose destination that you want to use in the event destination."""


# --- restJson1 ser/de ---
def _serialize_json(value: KinesisFirehoseDestination) -> dict:
    out: dict = {}
    if "delivery_stream_arn" in value:
        out["DeliveryStreamArn"] = value["delivery_stream_arn"]
    if "iam_role_arn" in value:
        out["IamRoleArn"] = value["iam_role_arn"]
    return out


def _deserialize_json(data: dict) -> KinesisFirehoseDestination:
    out: KinesisFirehoseDestination = {}  # type: ignore[typeddict-item]
    if data.get("DeliveryStreamArn") is not None:
        out["delivery_stream_arn"] = data["DeliveryStreamArn"]
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    return out
