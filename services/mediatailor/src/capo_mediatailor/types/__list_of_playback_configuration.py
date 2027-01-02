"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfPlaybackConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.playback_configuration

__listOfPlaybackConfiguration: TypeAlias = list[
    "capo_mediatailor.types.playback_configuration.PlaybackConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPlaybackConfiguration:
    import capo_mediatailor.types.playback_configuration

    out: __listOfPlaybackConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediatailor.types.playback_configuration._deserialize_json(item)
        )
    return out
