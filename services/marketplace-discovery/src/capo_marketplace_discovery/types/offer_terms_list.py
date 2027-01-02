"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#OfferTermsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.offer_term

OfferTermsList: TypeAlias = list[
    "capo_marketplace_discovery.types.offer_term.OfferTerm"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OfferTermsList:
    import capo_marketplace_discovery.types.offer_term

    out: OfferTermsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_discovery.types.offer_term._deserialize_json(item))
    return out
