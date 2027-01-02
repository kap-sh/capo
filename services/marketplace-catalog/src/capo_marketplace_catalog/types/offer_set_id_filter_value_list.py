"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_set_id_string

OfferSetIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_set_id_string.OfferSetIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetIdFilterValueList) -> list:
    return list(value)
