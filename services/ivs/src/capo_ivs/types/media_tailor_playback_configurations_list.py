"""Generated from Smithy shape ``com.amazonaws.ivs#MediaTailorPlaybackConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.media_tailor_playback_configuration

MediaTailorPlaybackConfigurationsList: TypeAlias = list[
    "capo_ivs.types.media_tailor_playback_configuration.MediaTailorPlaybackConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MediaTailorPlaybackConfigurationsList) -> list:
    import capo_ivs.types.media_tailor_playback_configuration

    out: list = []
    for item in value:
        out.append(
            capo_ivs.types.media_tailor_playback_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> MediaTailorPlaybackConfigurationsList:
    import capo_ivs.types.media_tailor_playback_configuration

    out: MediaTailorPlaybackConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs.types.media_tailor_playback_configuration._deserialize_json(item)
        )
    return out
