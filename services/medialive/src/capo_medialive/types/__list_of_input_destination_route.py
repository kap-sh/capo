"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDestinationRoute``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_destination_route

__listOfInputDestinationRoute: TypeAlias = list[
    "capo_medialive.types.input_destination_route.InputDestinationRoute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputDestinationRoute:
    import capo_medialive.types.input_destination_route

    out: __listOfInputDestinationRoute = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_destination_route._deserialize_json(item))
    return out
