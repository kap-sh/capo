"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfVersionInformation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.version_information

__listOfVersionInformation: TypeAlias = list[
    "capo_greengrass.types.version_information.VersionInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVersionInformation:
    import capo_greengrass.types.version_information

    out: __listOfVersionInformation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.version_information._deserialize_json(item))
    return out
