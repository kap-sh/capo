"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#KinesisFirehoseInputUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.resource_arn
    import capo_kinesis_analytics.types.role_arn


class KinesisFirehoseInputUpdate(TypedDict, closed=True):
    resource_arn_update: NotRequired[
        "capo_kinesis_analytics.types.resource_arn.ResourceARN"
    ]
    """<p>Amazon Resource Name (ARN) of the input Amazon Kinesis Firehose delivery stream to read.</p>"""
    role_arn_update: NotRequired["capo_kinesis_analytics.types.role_arn.RoleARN"]
    """<p>ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf. You need to grant the necessary permissions to this role.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KinesisFirehoseInputUpdate) -> dict:
    out: dict = {}
    if "resource_arn_update" in value:
        out["ResourceARNUpdate"] = value["resource_arn_update"]
    if "role_arn_update" in value:
        out["RoleARNUpdate"] = value["role_arn_update"]
    return out
