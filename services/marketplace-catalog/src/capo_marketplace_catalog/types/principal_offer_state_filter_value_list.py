"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferStateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_state_string

PrincipalOfferStateFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_state_string.PrincipalOfferStateString"
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferStateFilterValueList) -> list:
    import capo_marketplace_catalog.types.principal_offer_state_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.principal_offer_state_string.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> PrincipalOfferStateFilterValueList:
    import capo_marketplace_catalog.types.principal_offer_state_string

    out: PrincipalOfferStateFilterValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.principal_offer_state_string.deserialize_json(
                item
            )
        )
    return out
