"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferBuyerAccountsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_buyer_accounts_string

PrincipalOfferBuyerAccountsList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_buyer_accounts_string.PrincipalOfferBuyerAccountsString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrincipalOfferBuyerAccountsList:
    return [item for item in data if item is not None]
