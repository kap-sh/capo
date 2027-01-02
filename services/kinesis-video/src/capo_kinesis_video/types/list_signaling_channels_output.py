"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ListSignalingChannelsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_info_list
    import capo_kinesis_video.types.next_token


class ListSignalingChannelsOutput(TypedDict, closed=True):
    channel_info_list: NotRequired[
        "capo_kinesis_video.types.channel_info_list.ChannelInfoList"
    ]
    """<p>An array of <code>ChannelInfo</code> objects.</p>"""
    next_token: NotRequired["capo_kinesis_video.types.next_token.NextToken"]
    """<p>If the response is truncated, the call returns this element with a token. To get the next batch of streams, use this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSignalingChannelsOutput:
    out: ListSignalingChannelsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ChannelInfoList") is not None:
        import capo_kinesis_video.types.channel_info_list

        out["channel_info_list"] = (
            capo_kinesis_video.types.channel_info_list._deserialize_json(
                data["ChannelInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
