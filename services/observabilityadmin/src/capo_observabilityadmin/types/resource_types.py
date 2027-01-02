"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ResourceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_type

ResourceTypes: TypeAlias = list[
    "capo_observabilityadmin.types.resource_type.ResourceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTypes) -> list:
    import capo_observabilityadmin.types.resource_type

    out: list = []
    for item in value:
        out.append(capo_observabilityadmin.types.resource_type._serialize_json(item))
    return out
