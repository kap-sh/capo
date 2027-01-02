"""Generated from Smithy shape ``com.amazonaws.datazone#EntityOwners``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.owner_properties_output

EntityOwners: TypeAlias = list[
    "capo_datazone.types.owner_properties_output.OwnerPropertiesOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EntityOwners:
    import capo_datazone.types.owner_properties_output

    out: EntityOwners = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.owner_properties_output._deserialize_json(item))
    return out
