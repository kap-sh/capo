"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#RegionalPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.regional_price

RegionalPriceList: TypeAlias = list[
    "capo_marketplace_discovery.types.regional_price.RegionalPrice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegionalPriceList:
    import capo_marketplace_discovery.types.regional_price

    out: RegionalPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.regional_price._deserialize_json(item)
        )
    return out
