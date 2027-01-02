"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputDestination``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_destination

__listOfInputDestination: TypeAlias = list[
    "capo_medialive.types.input_destination.InputDestination"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputDestination:
    import capo_medialive.types.input_destination

    out: __listOfInputDestination = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_destination._deserialize_json(item))
    return out
