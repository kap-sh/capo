"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#AttributeMappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rolesanywhere.types.attribute_mapping

AttributeMappings: TypeAlias = list[
    "capo_rolesanywhere.types.attribute_mapping.AttributeMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeMappings:
    import capo_rolesanywhere.types.attribute_mapping

    out: AttributeMappings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rolesanywhere.types.attribute_mapping._deserialize_json(item))
    return out
