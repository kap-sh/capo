"""Generated from Smithy shape ``com.amazonaws.firehose#KinesisStreamSourceDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.delivery_start_timestamp
    import capo_firehose.types.kinesis_stream_arn
    import capo_firehose.types.role_arn


class KinesisStreamSourceDescription(TypedDict, closed=True):
    kinesis_stream_arn: NotRequired[
        "capo_firehose.types.kinesis_stream_arn.KinesisStreamARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the source Kinesis data stream. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams">Amazon Kinesis Data Streams ARN Format</a>.</p>"""
    role_arn: NotRequired["capo_firehose.types.role_arn.RoleARN"]
    """<p>The ARN of the role used by the source Kinesis data stream. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-iam">Amazon Web Services Identity and Access Management (IAM) ARN Format</a>.</p>"""
    delivery_start_timestamp: NotRequired[
        "capo_firehose.types.delivery_start_timestamp.DeliveryStartTimestamp"
    ]
    """<p>Firehose starts retrieving records from the Kinesis data stream starting with this timestamp.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> KinesisStreamSourceDescription:
    out: KinesisStreamSourceDescription = {}  # type: ignore[typeddict-item]
    if data.get("KinesisStreamARN") is not None:
        out["kinesis_stream_arn"] = data["KinesisStreamARN"]
    if data.get("RoleARN") is not None:
        out["role_arn"] = data["RoleARN"]
    if data.get("DeliveryStartTimestamp") is not None:
        import capo_firehose.types.delivery_start_timestamp

        out["delivery_start_timestamp"] = (
            capo_firehose.types.delivery_start_timestamp._deserialize_aws_json_1_1(
                data["DeliveryStartTimestamp"]
            )
        )
    return out
