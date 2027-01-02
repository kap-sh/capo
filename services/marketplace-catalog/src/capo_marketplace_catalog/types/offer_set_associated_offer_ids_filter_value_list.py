"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetAssociatedOfferIdsFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_set_associated_offer_ids_string

OfferSetAssociatedOfferIdsFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_set_associated_offer_ids_string.OfferSetAssociatedOfferIdsString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetAssociatedOfferIdsFilterValueList) -> list:
    return list(value)
