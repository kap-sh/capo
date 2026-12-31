"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfAc4Presentation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.ac4_presentation

__listOfAc4Presentation: TypeAlias = list[
    "capo_medialive.types.ac4_presentation.Ac4Presentation"
]


# --- restJson1 ser/de ---
def serialize_json(value: __listOfAc4Presentation) -> list:
    import capo_medialive.types.ac4_presentation

    out: list = []
    for item in value:
        out.append(capo_medialive.types.ac4_presentation.serialize_json(item))
    return out


def deserialize_json(data: list) -> __listOfAc4Presentation:
    import capo_medialive.types.ac4_presentation

    out: __listOfAc4Presentation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.ac4_presentation.deserialize_json(item))
    return out
