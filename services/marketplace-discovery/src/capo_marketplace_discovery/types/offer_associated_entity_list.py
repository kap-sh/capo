"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#OfferAssociatedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_associated_entity

OfferAssociatedEntityList: TypeAlias = list[
    "capo_marketplace_discovery.types.offer_associated_entity.OfferAssociatedEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OfferAssociatedEntityList:
    import capo_marketplace_discovery.types.offer_associated_entity

    out: OfferAssociatedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.offer_associated_entity._deserialize_json(
                item
            )
        )
    return out
