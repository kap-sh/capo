"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingBadgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_badge

ListingBadgeList: TypeAlias = list[
    "capo_marketplace_discovery.types.listing_badge.ListingBadge"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListingBadgeList:
    import capo_marketplace_discovery.types.listing_badge

    out: ListingBadgeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.listing_badge._deserialize_json(item)
        )
    return out
