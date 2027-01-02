"""Generated from Smithy shape ``com.amazonaws.datazone#AssetInDataProductListingItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.asset_in_data_product_listing_item

AssetInDataProductListingItems: TypeAlias = list[
    "capo_datazone.types.asset_in_data_product_listing_item.AssetInDataProductListingItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetInDataProductListingItems:
    import capo_datazone.types.asset_in_data_product_listing_item

    out: AssetInDataProductListingItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.asset_in_data_product_listing_item._deserialize_json(
                item
            )
        )
    return out
