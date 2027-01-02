"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfDestinationConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_configuration_request

__listOfDestinationConfigurationRequest: TypeAlias = list[
    "capo_mediaconnect.types.destination_configuration_request.DestinationConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfDestinationConfigurationRequest) -> list:
    import capo_mediaconnect.types.destination_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.destination_configuration_request._serialize_json(
                item
            )
        )
    return out
