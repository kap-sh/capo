"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfOutputDestination``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.output_destination

__listOfOutputDestination: TypeAlias = list[
    "capo_medialive.types.output_destination.OutputDestination"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfOutputDestination) -> list:
    import capo_medialive.types.output_destination

    out: list = []
    for item in value:
        out.append(capo_medialive.types.output_destination._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfOutputDestination:
    import capo_medialive.types.output_destination

    out: __listOfOutputDestination = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.output_destination._deserialize_json(item))
    return out
