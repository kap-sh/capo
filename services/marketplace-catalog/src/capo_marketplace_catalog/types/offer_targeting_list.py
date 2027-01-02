"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferTargetingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_targeting_string

OfferTargetingList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_targeting_string.OfferTargetingString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OfferTargetingList:
    import capo_marketplace_catalog.types.offer_targeting_string

    out: OfferTargetingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.offer_targeting_string._deserialize_json(
                item
            )
        )
    return out
