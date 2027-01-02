"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferBuyerAccountsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_buyer_accounts_string

OfferBuyerAccountsList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_buyer_accounts_string.OfferBuyerAccountsString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OfferBuyerAccountsList:
    return [item for item in data if item is not None]
