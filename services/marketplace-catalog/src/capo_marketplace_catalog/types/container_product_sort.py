"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContainerProductSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.container_product_sort_by
    import capo_marketplace_catalog.types.sort_order


class ContainerProductSort(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_marketplace_catalog.types.container_product_sort_by.ContainerProductSortBy"
    ]
    """<p>Field to sort the container products by.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>The sorting order. Can be <code>ASCENDING</code> or <code>DESCENDING</code>. The default value is <code>DESCENDING</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerProductSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_marketplace_catalog.types.container_product_sort_by

        out["SortBy"] = (
            capo_marketplace_catalog.types.container_product_sort_by._serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
