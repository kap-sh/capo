"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferBuyerAccountsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter_wildcard


class PrincipalOfferBuyerAccountsFilter(TypedDict, closed=True):
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_buyer_accounts_filter_wildcard.PrincipalOfferBuyerAccountsFilterWildcard"
    ]
    """<p>Allows filtering on the <code>BuyerAccounts</code> of a principal offer with wild card input.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferBuyerAccountsFilter) -> dict:
    out: dict = {}
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out


def deserialize_json(data: dict) -> PrincipalOfferBuyerAccountsFilter:
    out: PrincipalOfferBuyerAccountsFilter = {}  # type: ignore[typeddict-item]
    if data.get("WildCardValue") is not None:
        out["wild_card_value"] = data["WildCardValue"]
    return out
