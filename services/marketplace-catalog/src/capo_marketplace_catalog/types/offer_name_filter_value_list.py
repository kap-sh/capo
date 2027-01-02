"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferNameFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_name_string

OfferNameFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_name_string.OfferNameString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferNameFilterValueList) -> list:
    return list(value)
