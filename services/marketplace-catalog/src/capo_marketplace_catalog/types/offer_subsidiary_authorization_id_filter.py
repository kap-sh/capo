"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSubsidiaryAuthorizationIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_subsidiary_authorization_id_filter_value_list


class OfferSubsidiaryAuthorizationIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_subsidiary_authorization_id_filter_value_list.OfferSubsidiaryAuthorizationIdFilterValueList"
    ]
    """<p>A list of subsidiary authorization IDs to filter offers by. You can include up to 10 subsidiary authorization IDs in this list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSubsidiaryAuthorizationIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_subsidiary_authorization_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_subsidiary_authorization_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out
