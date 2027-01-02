"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#GetDASHStreamingSessionURLOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.dash_streaming_session_url


class GetDASHStreamingSessionURLOutput(TypedDict, closed=True):
    dash_streaming_session_url: NotRequired[
        "capo_kinesis_video_archived_media.types.dash_streaming_session_url.DASHStreamingSessionURL"
    ]
    """<p>The URL (containing the session token) that a media player can use to retrieve the MPEG-DASH manifest.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDASHStreamingSessionURLOutput:
    out: GetDASHStreamingSessionURLOutput = {}  # type: ignore[typeddict-item]
    if data.get("DASHStreamingSessionURL") is not None:
        out["dash_streaming_session_url"] = data["DASHStreamingSessionURL"]
    return out
