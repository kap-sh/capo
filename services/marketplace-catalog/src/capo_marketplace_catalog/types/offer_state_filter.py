"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferStateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_state_filter_value_list


class OfferStateFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_state_filter_value_list.OfferStateFilterValueList"
    ]
    """<p>Allows filtering on the <code>State</code> of an offer with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferStateFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_state_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_state_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out
