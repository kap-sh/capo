"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SellerEngagementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.seller_engagement

SellerEngagementList: TypeAlias = list[
    "capo_marketplace_discovery.types.seller_engagement.SellerEngagement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SellerEngagementList:
    import capo_marketplace_discovery.types.seller_engagement

    out: SellerEngagementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.seller_engagement._deserialize_json(item)
        )
    return out
