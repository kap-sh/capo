"""Generated from Smithy shape ``com.amazonaws.kinesisvideowebrtcstorage#JoinStorageSessionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_webrtc_storage.types.channel_arn


class JoinStorageSessionInput(TypedDict, closed=True):
    channel_arn: "capo_kinesis_video_webrtc_storage.types.channel_arn.ChannelArn"
    """<p> The Amazon Resource Name (ARN) of the signaling channel. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JoinStorageSessionInput) -> dict:
    out: dict = {}
    out["channelArn"] = value["channel_arn"]
    return out
