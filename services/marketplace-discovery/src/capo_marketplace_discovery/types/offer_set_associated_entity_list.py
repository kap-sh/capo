"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#OfferSetAssociatedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_set_associated_entity

OfferSetAssociatedEntityList: TypeAlias = list[
    "capo_marketplace_discovery.types.offer_set_associated_entity.OfferSetAssociatedEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OfferSetAssociatedEntityList:
    import capo_marketplace_discovery.types.offer_set_associated_entity

    out: OfferSetAssociatedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.offer_set_associated_entity._deserialize_json(
                item
            )
        )
    return out
