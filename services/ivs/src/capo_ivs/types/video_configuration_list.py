"""Generated from Smithy shape ``com.amazonaws.ivs#VideoConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.video_configuration

VideoConfigurationList: TypeAlias = list[
    "capo_ivs.types.video_configuration.VideoConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VideoConfigurationList:
    import capo_ivs.types.video_configuration

    out: VideoConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.video_configuration._deserialize_json(item))
    return out
