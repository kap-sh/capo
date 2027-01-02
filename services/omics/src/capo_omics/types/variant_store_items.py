"""Generated from Smithy shape ``com.amazonaws.omics#VariantStoreItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.variant_store_item

VariantStoreItems: TypeAlias = list[
    "capo_omics.types.variant_store_item.VariantStoreItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VariantStoreItems:
    import capo_omics.types.variant_store_item

    out: VariantStoreItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.variant_store_item._deserialize_json(item))
    return out
