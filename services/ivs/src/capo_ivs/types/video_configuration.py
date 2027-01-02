"""Generated from Smithy shape ``com.amazonaws.ivs#VideoConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.integer
    import capo_ivs.types.string


class VideoConfiguration(TypedDict, closed=True):
    avc_profile: NotRequired["capo_ivs.types.string.String"]
    """<p>(Deprecated) Indicates to the decoder the requirements for decoding the stream. For definitions of the valid values, see the H.264 specification. This is populated only when VideoConfiguration is part of the deprecated IngestConfiguration; otherwise, this is an empty string.</p>"""
    avc_level: NotRequired["capo_ivs.types.string.String"]
    """<p>(Deprecated) Indicates the degree of required decoder performance for a profile. Normally this is set automatically by the encoder. For details, see the H.264 specification. This is populated only when VideoConfiguration is part of the deprecated IngestConfiguration; otherwise, this is an empty string.</p>"""
    codec: NotRequired["capo_ivs.types.string.String"]
    """<p>Codec used for the video encoding.</p>"""
    encoder: NotRequired["capo_ivs.types.string.String"]
    """<p>Software or hardware used to encode the video.</p>"""
    target_bitrate: "capo_ivs.types.integer.Integer"
    """<p>The expected ingest bitrate (bits per second). This is configured in the encoder.</p>"""
    target_framerate: "capo_ivs.types.integer.Integer"
    """<p>The expected ingest framerate. This is configured in the encoder.</p>"""
    video_height: "capo_ivs.types.integer.Integer"
    """<p>Video-resolution height in pixels.</p>"""
    video_width: "capo_ivs.types.integer.Integer"
    """<p>Video-resolution width in pixels.</p>"""
    level: NotRequired["capo_ivs.types.string.String"]
    """<p>Indicates the degree of required decoder performance for a profile. Normally this is set automatically by the encoder. When an AVC codec is used, this field has the same value as <code>avcLevel</code>.</p>"""
    track: NotRequired["capo_ivs.types.string.String"]
    """<p>Name of the video track. If multitrack is not enabled, this is Track0 (the sole track).</p>"""
    profile: NotRequired["capo_ivs.types.string.String"]
    """<p>Indicates to the decoder the requirements for decoding the stream. When an AVC codec is used, this field has the same value as <code>avcProfile</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VideoConfiguration:
    out: VideoConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("avcProfile") is not None:
        out["avc_profile"] = data["avcProfile"]
    if data.get("avcLevel") is not None:
        out["avc_level"] = data["avcLevel"]
    if data.get("codec") is not None:
        out["codec"] = data["codec"]
    if data.get("encoder") is not None:
        out["encoder"] = data["encoder"]
    if data.get("targetBitrate") is not None:
        out["target_bitrate"] = data["targetBitrate"]
    else:
        out["target_bitrate"] = 0
    if data.get("targetFramerate") is not None:
        out["target_framerate"] = data["targetFramerate"]
    else:
        out["target_framerate"] = 0
    if data.get("videoHeight") is not None:
        out["video_height"] = data["videoHeight"]
    else:
        out["video_height"] = 0
    if data.get("videoWidth") is not None:
        out["video_width"] = data["videoWidth"]
    else:
        out["video_width"] = 0
    if data.get("level") is not None:
        out["level"] = data["level"]
    if data.get("track") is not None:
        out["track"] = data["track"]
    if data.get("profile") is not None:
        out["profile"] = data["profile"]
    return out
