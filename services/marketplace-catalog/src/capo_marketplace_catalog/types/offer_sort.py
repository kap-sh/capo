"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_sort_by
    import capo_marketplace_catalog.types.sort_order


class OfferSort(TypedDict, closed=True):
    sort_by: NotRequired["capo_marketplace_catalog.types.offer_sort_by.OfferSortBy"]
    """<p>Allows to sort offers.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>Allows to sort offers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_marketplace_catalog.types.offer_sort_by

        out["SortBy"] = capo_marketplace_catalog.types.offer_sort_by._serialize_json(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
