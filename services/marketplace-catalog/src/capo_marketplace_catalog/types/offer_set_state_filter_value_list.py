"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetStateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_set_state_string

OfferSetStateFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_set_state_string.OfferSetStateString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetStateFilterValueList) -> list:
    import capo_marketplace_catalog.types.offer_set_state_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.offer_set_state_string._serialize_json(item)
        )
    return out
