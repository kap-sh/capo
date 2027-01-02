"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputChannelLevel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_channel_level

__listOfInputChannelLevel: TypeAlias = list[
    "capo_medialive.types.input_channel_level.InputChannelLevel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputChannelLevel) -> list:
    import capo_medialive.types.input_channel_level

    out: list = []
    for item in value:
        out.append(capo_medialive.types.input_channel_level._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInputChannelLevel:
    import capo_medialive.types.input_channel_level

    out: __listOfInputChannelLevel = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_channel_level._deserialize_json(item))
    return out
