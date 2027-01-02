"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferResaleAuthorizationIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_resale_authorization_id_filter_value_list


class OfferResaleAuthorizationIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_resale_authorization_id_filter_value_list.OfferResaleAuthorizationIdFilterValueList"
    ]
    """<p>Allows filtering on the <code>ResaleAuthorizationId</code> of an offer with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferResaleAuthorizationIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_resale_authorization_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_resale_authorization_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out
