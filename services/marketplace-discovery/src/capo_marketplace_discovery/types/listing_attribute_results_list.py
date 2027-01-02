"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_attribute_results

ListingAttributeResultsList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_attribute_results.ListingAttributeResults"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingAttributeResultsList:
    import capo_marketplace_discovery.types.listing_attribute_results

    out: ListingAttributeResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_attribute_results._deserialize_json(
                item
            )
        )
    return out
