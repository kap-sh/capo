"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_sort_by
    import capo_marketplace_catalog.types.sort_order


class PrincipalOfferSort(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_sort_by.PrincipalOfferSortBy"
    ]
    """<p>Allows to sort principal offers.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>Allows to sort principal offers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_marketplace_catalog.types.principal_offer_sort_by

        out["SortBy"] = (
            capo_marketplace_catalog.types.principal_offer_sort_by._serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
