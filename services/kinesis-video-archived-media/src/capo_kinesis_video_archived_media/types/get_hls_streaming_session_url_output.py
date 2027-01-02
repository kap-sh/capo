"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#GetHLSStreamingSessionURLOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.hls_streaming_session_url


class GetHLSStreamingSessionURLOutput(TypedDict, closed=True):
    hls_streaming_session_url: NotRequired[
        "capo_kinesis_video_archived_media.types.hls_streaming_session_url.HLSStreamingSessionURL"
    ]
    """<p>The URL (containing the session token) that a media player can use to retrieve the HLS master playlist.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetHLSStreamingSessionURLOutput:
    out: GetHLSStreamingSessionURLOutput = {}  # type: ignore[typeddict-item]
    if data.get("HLSStreamingSessionURL") is not None:
        out["hls_streaming_session_url"] = data["HLSStreamingSessionURL"]
    return out
