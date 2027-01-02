"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMediaStreamOutputConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream_output_configuration

__listOfMediaStreamOutputConfiguration: TypeAlias = list[
    "capo_mediaconnect.types.media_stream_output_configuration.MediaStreamOutputConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMediaStreamOutputConfiguration:
    import capo_mediaconnect.types.media_stream_output_configuration

    out: __listOfMediaStreamOutputConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.media_stream_output_configuration._deserialize_json(
                item
            )
        )
    return out
