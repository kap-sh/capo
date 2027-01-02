"""Generated from Smithy shape ``com.amazonaws.omics#RegistryMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.registry_mapping

RegistryMappingsList: TypeAlias = list[
    "capo_omics.types.registry_mapping.RegistryMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryMappingsList) -> list:
    import capo_omics.types.registry_mapping

    out: list = []
    for item in value:
        out.append(capo_omics.types.registry_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RegistryMappingsList:
    import capo_omics.types.registry_mapping

    out: RegistryMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.registry_mapping._deserialize_json(item))
    return out
