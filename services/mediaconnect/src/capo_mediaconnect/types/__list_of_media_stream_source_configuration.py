"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMediaStreamSourceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream_source_configuration

__listOfMediaStreamSourceConfiguration: TypeAlias = list[
    "capo_mediaconnect.types.media_stream_source_configuration.MediaStreamSourceConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMediaStreamSourceConfiguration:
    import capo_mediaconnect.types.media_stream_source_configuration

    out: __listOfMediaStreamSourceConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.media_stream_source_configuration._deserialize_json(
                item
            )
        )
    return out
