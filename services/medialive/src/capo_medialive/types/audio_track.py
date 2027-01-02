"""Generated from Smithy shape ``com.amazonaws.medialive#AudioTrack``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1
    import capo_medialive.types.audio_pre_mixer_settings


class AudioTrack(TypedDict, closed=True):
    track: NotRequired["capo_medialive.types.__integer_min1.__integerMin1"]
    """1-based integer value that maps to a specific audio track"""
    premix_settings: NotRequired[
        "capo_medialive.types.audio_pre_mixer_settings.AudioPreMixerSettings"
    ]
    """Optional audio pre-mixer settings for this track. When specified, allows per-track audio processing including channel remixing, gain adjustment, and loudness normalization before interleaving."""


# --- restJson1 ser/de ---
def _serialize_json(value: AudioTrack) -> dict:
    out: dict = {}
    if "track" in value:
        out["track"] = value["track"]
    if "premix_settings" in value:
        import capo_medialive.types.audio_pre_mixer_settings

        out["premixSettings"] = (
            capo_medialive.types.audio_pre_mixer_settings._serialize_json(
                value["premix_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AudioTrack:
    out: AudioTrack = {}  # type: ignore[typeddict-item]
    if data.get("track") is not None:
        out["track"] = data["track"]
    if data.get("premixSettings") is not None:
        import capo_medialive.types.audio_pre_mixer_settings

        out["premix_settings"] = (
            capo_medialive.types.audio_pre_mixer_settings._deserialize_json(
                data["premixSettings"]
            )
        )
    return out
