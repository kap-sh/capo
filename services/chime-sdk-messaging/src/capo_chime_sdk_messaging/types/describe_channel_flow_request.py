"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#DescribeChannelFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn


class DescribeChannelFlowRequest(TypedDict, closed=True):
    channel_flow_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the channel flow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeChannelFlowRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeChannelFlowRequest:
    out: DescribeChannelFlowRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelFlowArn") is not None:
        out["channel_flow_arn"] = data["ChannelFlowArn"]
    else:
        out["channel_flow_arn"] = ""
    return out
