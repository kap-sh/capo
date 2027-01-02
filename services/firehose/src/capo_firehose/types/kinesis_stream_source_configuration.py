"""Generated from Smithy shape ``com.amazonaws.firehose#KinesisStreamSourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.kinesis_stream_arn
    import capo_firehose.types.role_arn


class KinesisStreamSourceConfiguration(TypedDict, closed=True):
    kinesis_stream_arn: "capo_firehose.types.kinesis_stream_arn.KinesisStreamARN"
    """<p>The ARN of the source Kinesis data stream. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kinesis-streams">Amazon Kinesis Data Streams ARN Format</a>.</p>"""
    role_arn: "capo_firehose.types.role_arn.RoleARN"
    """<p>The ARN of the role that provides access to the source Kinesis data stream. For more information, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-iam">Amazon Web Services Identity and Access Management (IAM) ARN Format</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KinesisStreamSourceConfiguration) -> dict:
    out: dict = {}
    out["KinesisStreamARN"] = value["kinesis_stream_arn"]
    out["RoleARN"] = value["role_arn"]
    return out
