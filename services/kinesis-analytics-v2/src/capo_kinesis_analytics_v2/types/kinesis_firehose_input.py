"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#KinesisFirehoseInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.resource_arn


class KinesisFirehoseInput(TypedDict, closed=True):
    resource_arn: "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the delivery stream.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KinesisFirehoseInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    return out
