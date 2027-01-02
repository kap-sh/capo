"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMediaStreamOutputConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream_output_configuration_request

__listOfMediaStreamOutputConfigurationRequest: TypeAlias = list[
    "capo_mediaconnect.types.media_stream_output_configuration_request.MediaStreamOutputConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfMediaStreamOutputConfigurationRequest) -> list:
    import capo_mediaconnect.types.media_stream_output_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.media_stream_output_configuration_request._serialize_json(
                item
            )
        )
    return out
