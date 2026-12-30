"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UsageBasedRateCardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.usage_based_rate_card_item

UsageBasedRateCardList: TypeAlias = list[
    "capo_marketplace_discovery.types.usage_based_rate_card_item.UsageBasedRateCardItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UsageBasedRateCardList:
    import capo_marketplace_discovery.types.usage_based_rate_card_item

    out: UsageBasedRateCardList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.usage_based_rate_card_item.deserialize_json(
                item
            )
        )
    return out
