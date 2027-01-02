"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContainerProductEntityIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.container_product_entity_id_string

ContainerProductEntityIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.container_product_entity_id_string.ContainerProductEntityIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerProductEntityIdFilterValueList) -> list:
    return list(value)
