"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfGroupInformation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.group_information

__listOfGroupInformation: TypeAlias = list[
    "capo_greengrass.types.group_information.GroupInformation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> __listOfGroupInformation:
    import capo_greengrass.types.group_information

    out: __listOfGroupInformation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.group_information.deserialize_json(item))
    return out
