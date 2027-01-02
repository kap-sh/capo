"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_sort_by
    import capo_marketplace_catalog.types.sort_order


class ResaleAuthorizationSort(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_sort_by.ResaleAuthorizationSortBy"
    ]
    """<p>Allows to sort ResaleAuthorization.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>Allows to sort ResaleAuthorization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_marketplace_catalog.types.resale_authorization_sort_by

        out["SortBy"] = (
            capo_marketplace_catalog.types.resale_authorization_sort_by._serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
