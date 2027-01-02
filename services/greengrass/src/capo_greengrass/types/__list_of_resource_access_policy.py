"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfResourceAccessPolicy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.resource_access_policy

__listOfResourceAccessPolicy: TypeAlias = list[
    "capo_greengrass.types.resource_access_policy.ResourceAccessPolicy"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfResourceAccessPolicy) -> list:
    import capo_greengrass.types.resource_access_policy

    out: list = []
    for item in value:
        out.append(capo_greengrass.types.resource_access_policy._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfResourceAccessPolicy:
    import capo_greengrass.types.resource_access_policy

    out: __listOfResourceAccessPolicy = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.resource_access_policy._deserialize_json(item))
    return out
