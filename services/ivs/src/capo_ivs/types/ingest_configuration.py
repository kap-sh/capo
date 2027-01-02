"""Generated from Smithy shape ``com.amazonaws.ivs#IngestConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.audio_configuration
    import capo_ivs.types.video_configuration


class IngestConfiguration(TypedDict, closed=True):
    video: NotRequired["capo_ivs.types.video_configuration.VideoConfiguration"]
    """<p>Encoder settings for video.</p>"""
    audio: NotRequired["capo_ivs.types.audio_configuration.AudioConfiguration"]
    """<p>Encoder settings for audio.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngestConfiguration:
    out: IngestConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("video") is not None:
        import capo_ivs.types.video_configuration

        out["video"] = capo_ivs.types.video_configuration._deserialize_json(
            data["video"]
        )
    if data.get("audio") is not None:
        import capo_ivs.types.audio_configuration

        out["audio"] = capo_ivs.types.audio_configuration._deserialize_json(
            data["audio"]
        )
    return out
