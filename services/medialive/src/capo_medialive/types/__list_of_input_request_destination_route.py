"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputRequestDestinationRoute``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_request_destination_route

__listOfInputRequestDestinationRoute: TypeAlias = list[
    "capo_medialive.types.input_request_destination_route.InputRequestDestinationRoute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputRequestDestinationRoute) -> list:
    import capo_medialive.types.input_request_destination_route

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.input_request_destination_route._serialize_json(item)
        )
    return out
