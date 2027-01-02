"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#FacetTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.search_facet_type

FacetTypeList: TypeAlias = list[
    "capo_marketplace_discovery.types.search_facet_type.SearchFacetType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FacetTypeList) -> list:
    import capo_marketplace_discovery.types.search_facet_type

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.search_facet_type._serialize_json(item)
        )
    return out
