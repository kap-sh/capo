"""Generated from Smithy shape ``com.amazonaws.ivs#AudioConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.integer
    import capo_ivs.types.string


class AudioConfiguration(TypedDict, closed=True):
    codec: NotRequired["capo_ivs.types.string.String"]
    """<p>Codec used for the audio encoding.</p>"""
    target_bitrate: "capo_ivs.types.integer.Integer"
    """<p>The expected ingest bitrate (bits per second). This is configured in the encoder.</p>"""
    sample_rate: "capo_ivs.types.integer.Integer"
    """<p>Number of audio samples recorded per second.</p>"""
    channels: "capo_ivs.types.integer.Integer"
    """<p>Number of audio channels.</p>"""
    track: NotRequired["capo_ivs.types.string.String"]
    """<p>Name of the audio track (if the stream has an audio track). If multitrack is not enabled, this is Track0 (the sole track).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AudioConfiguration:
    out: AudioConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("codec") is not None:
        out["codec"] = data["codec"]
    if data.get("targetBitrate") is not None:
        out["target_bitrate"] = data["targetBitrate"]
    else:
        out["target_bitrate"] = 0
    if data.get("sampleRate") is not None:
        out["sample_rate"] = data["sampleRate"]
    else:
        out["sample_rate"] = 0
    if data.get("channels") is not None:
        out["channels"] = data["channels"]
    else:
        out["channels"] = 0
    if data.get("track") is not None:
        out["track"] = data["track"]
    return out
