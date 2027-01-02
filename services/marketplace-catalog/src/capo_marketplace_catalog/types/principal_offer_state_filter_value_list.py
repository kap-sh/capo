"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferStateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_state_string

PrincipalOfferStateFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_state_string.PrincipalOfferStateString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferStateFilterValueList) -> list:
    import capo_marketplace_catalog.types.principal_offer_state_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.principal_offer_state_string._serialize_json(
                item
            )
        )
    return out
