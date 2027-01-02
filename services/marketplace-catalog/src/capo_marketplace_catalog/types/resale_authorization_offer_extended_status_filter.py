"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationOfferExtendedStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter_value_list


class ResaleAuthorizationOfferExtendedStatusFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter_value_list.ResaleAuthorizationOfferExtendedStatusFilterValueList"
    ]
    """<p>Allows filtering on the <code>OfferExtendedStatus</code> of a ResaleAuthorization with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationOfferExtendedStatusFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.resale_authorization_offer_extended_status_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out
