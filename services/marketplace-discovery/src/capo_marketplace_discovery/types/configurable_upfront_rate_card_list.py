"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ConfigurableUpfrontRateCardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.configurable_upfront_rate_card_item

ConfigurableUpfrontRateCardList: TypeAlias = list[
    "capo_marketplace_discovery.types.configurable_upfront_rate_card_item.ConfigurableUpfrontRateCardItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfigurableUpfrontRateCardList:
    import capo_marketplace_discovery.types.configurable_upfront_rate_card_item

    out: ConfigurableUpfrontRateCardList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.configurable_upfront_rate_card_item._deserialize_json(
                item
            )
        )
    return out
