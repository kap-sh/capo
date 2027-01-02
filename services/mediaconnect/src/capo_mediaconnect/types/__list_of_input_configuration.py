"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfInputConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.input_configuration

__listOfInputConfiguration: TypeAlias = list[
    "capo_mediaconnect.types.input_configuration.InputConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputConfiguration:
    import capo_mediaconnect.types.input_configuration

    out: __listOfInputConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.input_configuration._deserialize_json(item))
    return out
