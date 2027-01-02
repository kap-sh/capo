"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.search_filter

SearchFilterList: TypeAlias = list[
    "capo_marketplace_discovery.types.search_filter.SearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFilterList) -> list:
    import capo_marketplace_discovery.types.search_filter

    out: list = []
    for item in value:
        out.append(capo_marketplace_discovery.types.search_filter._serialize_json(item))
    return out
