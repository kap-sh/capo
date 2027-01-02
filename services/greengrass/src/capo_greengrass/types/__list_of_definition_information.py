"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfDefinitionInformation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.definition_information

__listOfDefinitionInformation: TypeAlias = list[
    "capo_greengrass.types.definition_information.DefinitionInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDefinitionInformation:
    import capo_greengrass.types.definition_information

    out: __listOfDefinitionInformation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.definition_information._deserialize_json(item))
    return out
