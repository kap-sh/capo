"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingFacetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_facet

ListingFacetList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_facet.ListingFacet"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingFacetList:
    import capo_marketplace_discovery.types.listing_facet

    out: ListingFacetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_facet._deserialize_json(item)
        )
    return out
