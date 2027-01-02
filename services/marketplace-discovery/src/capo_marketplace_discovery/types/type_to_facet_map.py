"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TypeToFacetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_facet_list
    import capo_marketplace_discovery.types.search_facet_type

TypeToFacetMap: TypeAlias = dict[
    "capo_marketplace_discovery.types.search_facet_type.SearchFacetType",
    "capo_marketplace_discovery.types.listing_facet_list.ListingFacetList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TypeToFacetMap:
    out: TypeToFacetMap = {}
    for key, value in data.items():
        import capo_marketplace_discovery.types.search_facet_type

        if value is None:
            continue
        import capo_marketplace_discovery.types.listing_facet_list

        out[
            capo_marketplace_discovery.types.search_facet_type._deserialize_json(key)
        ] = capo_marketplace_discovery.types.listing_facet_list._deserialize_json(value)
    return out
