"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#KinesisFirehoseOutputUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.resource_arn


class KinesisFirehoseOutputUpdate(TypedDict, closed=True):
    resource_arn_update: "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the delivery stream to write to. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KinesisFirehoseOutputUpdate) -> dict:
    out: dict = {}
    out["ResourceARNUpdate"] = value["resource_arn_update"]
    return out
