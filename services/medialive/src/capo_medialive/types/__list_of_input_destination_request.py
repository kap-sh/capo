"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDestinationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_destination_request

__listOfInputDestinationRequest: TypeAlias = list[
    "capo_medialive.types.input_destination_request.InputDestinationRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputDestinationRequest) -> list:
    import capo_medialive.types.input_destination_request

    out: list = []
    for item in value:
        out.append(capo_medialive.types.input_destination_request._serialize_json(item))
    return out
