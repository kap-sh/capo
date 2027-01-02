"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeSignalingChannelInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_name
    import capo_kinesis_video.types.resource_arn


class DescribeSignalingChannelInput(TypedDict, closed=True):
    channel_name: NotRequired["capo_kinesis_video.types.channel_name.ChannelName"]
    """<p>The name of the signaling channel that you want to describe.</p>"""
    channel_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The ARN of the signaling channel that you want to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSignalingChannelInput) -> dict:
    out: dict = {}
    if "channel_name" in value:
        out["ChannelName"] = value["channel_name"]
    if "channel_arn" in value:
        out["ChannelARN"] = value["channel_arn"]
    return out
