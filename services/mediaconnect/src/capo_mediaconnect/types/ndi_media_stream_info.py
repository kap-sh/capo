"""Generated from Smithy shape ``com.amazonaws.mediaconnect#NdiMediaStreamInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.color_information
    import capo_mediaconnect.types.frame_resolution
    import capo_mediaconnect.types.scan_mode


class NdiMediaStreamInfo(TypedDict, closed=True):
    stream_type: NotRequired["str"]
    """<p> The type of media stream (for example, <code>Video</code> or <code>Audio</code>). </p>"""
    codec: NotRequired["str"]
    """<p> The codec used for the media stream. For NDI sources, use <code>speed-hq</code>. </p>"""
    stream_id: NotRequired["int"]
    """<p> A unique identifier for the media stream. </p>"""
    scan_mode: NotRequired["capo_mediaconnect.types.scan_mode.ScanMode"]
    """<p> The method used to display video frames. Used when the <code>streamType</code> is <code>Video</code>.</p>"""
    color: NotRequired["capo_mediaconnect.types.color_information.ColorInformation"]
    """<p> The color signaling of the video stream. Used when the <code>streamType</code> is <code>Video</code>. </p>"""
    frame_resolution: NotRequired[
        "capo_mediaconnect.types.frame_resolution.FrameResolution"
    ]
    """<p> The width and height dimensions of the video frame in pixels. Used when the <code>streamType</code> is <code>Video</code>. </p>"""
    frame_rate: NotRequired["str"]
    """<p> The number of video frames displayed per second. Used when the <code>streamType</code> is <code>Video</code>. </p>"""
    channels: NotRequired["int"]
    """<p> The number of audio channels in the stream. Used when the <code>streamType</code> is <code>Audio</code>.</p>"""
    sample_rate: NotRequired["int"]
    """<p> The number of audio samples captured per second, measured in kilohertz (kHz). Used when the <code>streamType</code> is <code>Audio</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NdiMediaStreamInfo:
    out: NdiMediaStreamInfo = {}  # type: ignore[typeddict-item]
    if data.get("streamType") is not None:
        out["stream_type"] = data["streamType"]
    if data.get("codec") is not None:
        out["codec"] = data["codec"]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("scanMode") is not None:
        import capo_mediaconnect.types.scan_mode

        out["scan_mode"] = capo_mediaconnect.types.scan_mode._deserialize_json(
            data["scanMode"]
        )
    if data.get("color") is not None:
        import capo_mediaconnect.types.color_information

        out["color"] = capo_mediaconnect.types.color_information._deserialize_json(
            data["color"]
        )
    if data.get("frameResolution") is not None:
        import capo_mediaconnect.types.frame_resolution

        out["frame_resolution"] = (
            capo_mediaconnect.types.frame_resolution._deserialize_json(
                data["frameResolution"]
            )
        )
    if data.get("frameRate") is not None:
        out["frame_rate"] = data["frameRate"]
    if data.get("channels") is not None:
        out["channels"] = data["channels"]
    if data.get("sampleRate") is not None:
        out["sample_rate"] = data["sampleRate"]
    return out
