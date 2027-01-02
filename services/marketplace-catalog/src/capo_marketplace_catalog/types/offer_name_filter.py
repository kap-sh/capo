"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferNameFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_name_filter_value_list
    import capo_marketplace_catalog.types.offer_name_string


class OfferNameFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_name_filter_value_list.OfferNameFilterValueList"
    ]
    """<p>Allows filtering on the <code>Name</code> of an offer with list input.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.offer_name_string.OfferNameString"
    ]
    """<p>Allows filtering on the <code>Name</code> of an offer with wild card input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferNameFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_name_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_name_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out
