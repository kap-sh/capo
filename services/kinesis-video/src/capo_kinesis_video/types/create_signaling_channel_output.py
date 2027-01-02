"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#CreateSignalingChannelOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn


class CreateSignalingChannelOutput(TypedDict, closed=True):
    channel_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the created channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSignalingChannelOutput:
    out: CreateSignalingChannelOutput = {}  # type: ignore[typeddict-item]
    if data.get("ChannelARN") is not None:
        out["channel_arn"] = data["ChannelARN"]
    return out
