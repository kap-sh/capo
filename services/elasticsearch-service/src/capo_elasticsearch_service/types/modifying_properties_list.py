"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ModifyingPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.modifying_properties

ModifyingPropertiesList: TypeAlias = list[
    "capo_elasticsearch_service.types.modifying_properties.ModifyingProperties"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModifyingPropertiesList:
    import capo_elasticsearch_service.types.modifying_properties

    out: ModifyingPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.modifying_properties._deserialize_json(
                item
            )
        )
    return out
