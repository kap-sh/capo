"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferCreatedBySourceFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_created_by_source_string

OfferCreatedBySourceFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_created_by_source_string.OfferCreatedBySourceString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferCreatedBySourceFilterValueList) -> list:
    import capo_marketplace_catalog.types.offer_created_by_source_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.offer_created_by_source_string._serialize_json(
                item
            )
        )
    return out
