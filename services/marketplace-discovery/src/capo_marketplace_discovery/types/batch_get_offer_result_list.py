"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetOfferResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.get_offer_result

BatchGetOfferResultList: TypeAlias = list[
    "capo_marketplace_discovery.types.get_offer_result.GetOfferResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetOfferResultList:
    import capo_marketplace_discovery.types.get_offer_result

    out: BatchGetOfferResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.get_offer_result._deserialize_json(item)
        )
    return out
