"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeSignalingChannelOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_info


class DescribeSignalingChannelOutput(TypedDict, closed=True):
    channel_info: NotRequired["capo_kinesis_video.types.channel_info.ChannelInfo"]
    """<p>A structure that encapsulates the specified signaling channel's metadata and properties.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSignalingChannelOutput:
    out: DescribeSignalingChannelOutput = {}  # type: ignore[typeddict-item]
    if data.get("ChannelInfo") is not None:
        import capo_kinesis_video.types.channel_info

        out["channel_info"] = capo_kinesis_video.types.channel_info._deserialize_json(
            data["ChannelInfo"]
        )
    return out
