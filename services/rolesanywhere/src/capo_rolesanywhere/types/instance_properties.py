"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#InstanceProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.instance_property

InstanceProperties: TypeAlias = list[
    "capo_rolesanywhere.types.instance_property.InstanceProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceProperties:
    import capo_rolesanywhere.types.instance_property

    out: InstanceProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.instance_property._deserialize_json(item))
    return out
