"""Generated from Smithy shape ``com.amazonaws.outposts#CatalogItemListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.catalog_item

CatalogItemListDefinition: TypeAlias = list[
    "capo_outposts.types.catalog_item.CatalogItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CatalogItemListDefinition:
    import capo_outposts.types.catalog_item

    out: CatalogItemListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.catalog_item._deserialize_json(item))
    return out
