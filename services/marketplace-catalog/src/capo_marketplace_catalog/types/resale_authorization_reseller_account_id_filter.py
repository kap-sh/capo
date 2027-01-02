"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationResellerAccountIDFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_value_list
    import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_wildcard


class ResaleAuthorizationResellerAccountIDFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_value_list.ResaleAuthorizationResellerAccountIDFilterValueList"
    ]
    """<p>Allows filtering on the <code>ResellerAccountID</code> of a ResaleAuthorization with list input.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_wildcard.ResaleAuthorizationResellerAccountIDFilterWildcard"
    ]
    """<p>Allows filtering on the <code>ResellerAccountID</code> of a ResaleAuthorization with wild card input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationResellerAccountIDFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_account_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out
