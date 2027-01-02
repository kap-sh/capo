"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfOutputChannelMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.output_channel_mapping

__listOfOutputChannelMapping: TypeAlias = list[
    "capo_mediaconvert.types.output_channel_mapping.OutputChannelMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfOutputChannelMapping) -> list:
    import capo_mediaconvert.types.output_channel_mapping

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.output_channel_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfOutputChannelMapping:
    import capo_mediaconvert.types.output_channel_mapping

    out: __listOfOutputChannelMapping = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.output_channel_mapping._deserialize_json(item)
        )
    return out
