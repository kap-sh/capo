"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#FulfillmentOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.fulfillment_option

FulfillmentOptionsList: TypeAlias = list[
    "capo_marketplace_discovery.types.fulfillment_option.FulfillmentOption"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FulfillmentOptionsList:
    import capo_marketplace_discovery.types.fulfillment_option

    out: FulfillmentOptionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.fulfillment_option._deserialize_json(item)
        )
    return out
