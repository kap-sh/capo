"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetNameFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_set_name_string

OfferSetNameFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_set_name_string.OfferSetNameString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetNameFilterValueList) -> list:
    return list(value)
