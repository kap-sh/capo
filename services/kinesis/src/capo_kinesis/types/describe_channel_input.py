"""Generated from Smithy shape ``com.amazonaws.kinesis#DescribeChannelInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.channel_arn


class DescribeChannelInput(TypedDict, closed=True):
    channel_arn: "capo_kinesis.types.channel_arn.ChannelARN"
    """<p>The Amazon Resource Name (ARN) of the channel to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeChannelInput) -> dict:
    out: dict = {}
    out["ChannelARN"] = value["channel_arn"]
    return out
