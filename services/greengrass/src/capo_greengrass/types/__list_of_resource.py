"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.resource

__listOfResource: TypeAlias = list["capo_greengrass.types.resource.Resource"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfResource) -> list:
    import capo_greengrass.types.resource

    out: list = []
    for item in value:
        out.append(capo_greengrass.types.resource._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfResource:
    import capo_greengrass.types.resource

    out: __listOfResource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.resource._deserialize_json(item))
    return out
