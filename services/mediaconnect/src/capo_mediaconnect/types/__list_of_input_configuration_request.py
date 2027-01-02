"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfInputConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.input_configuration_request

__listOfInputConfigurationRequest: TypeAlias = list[
    "capo_mediaconnect.types.input_configuration_request.InputConfigurationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputConfigurationRequest) -> list:
    import capo_mediaconnect.types.input_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.input_configuration_request._serialize_json(item)
        )
    return out
