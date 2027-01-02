"""Generated from Smithy shape ``com.amazonaws.ivs#AudioConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.audio_configuration

AudioConfigurationList: TypeAlias = list[
    "capo_ivs.types.audio_configuration.AudioConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AudioConfigurationList:
    import capo_ivs.types.audio_configuration

    out: AudioConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.audio_configuration._deserialize_json(item))
    return out
