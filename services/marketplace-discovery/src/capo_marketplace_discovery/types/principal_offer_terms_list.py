"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PrincipalOfferTermsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.principal_offer_term

PrincipalOfferTermsList: TypeAlias = list[
    "capo_marketplace_discovery.types.principal_offer_term.PrincipalOfferTerm"
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferTermsList) -> list:
    import capo_marketplace_discovery.types.principal_offer_term

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.principal_offer_term.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> PrincipalOfferTermsList:
    import capo_marketplace_discovery.types.principal_offer_term

    out: PrincipalOfferTermsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.principal_offer_term.deserialize_json(item)
        )
    return out
