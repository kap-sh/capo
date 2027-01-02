"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferEntityIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_entity_id_string

OfferEntityIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_entity_id_string.OfferEntityIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferEntityIdFilterValueList) -> list:
    return list(value)
