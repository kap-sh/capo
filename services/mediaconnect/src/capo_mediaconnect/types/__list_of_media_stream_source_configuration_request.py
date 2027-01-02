"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMediaStreamSourceConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream_source_configuration_request

__listOfMediaStreamSourceConfigurationRequest: TypeAlias = list[
    "capo_mediaconnect.types.media_stream_source_configuration_request.MediaStreamSourceConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMediaStreamSourceConfigurationRequest) -> list:
    import capo_mediaconnect.types.media_stream_source_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.media_stream_source_configuration_request._serialize_json(
                item
            )
        )
    return out
