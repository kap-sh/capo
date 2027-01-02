"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#MachineLearningProductSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.machine_learning_product_sort_by
    import capo_marketplace_catalog.types.sort_order


class MachineLearningProductSort(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_marketplace_catalog.types.machine_learning_product_sort_by.MachineLearningProductSortBy"
    ]
    """<p>The field to sort by. Valid values: <code>EntityId</code>, <code>LastModifiedDate</code>, <code>ProductTitle</code>, and <code>Visibility</code>.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>The sort order. Valid values are <code>ASC</code> (ascending) and <code>DESC</code> (descending).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MachineLearningProductSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_marketplace_catalog.types.machine_learning_product_sort_by

        out["SortBy"] = (
            capo_marketplace_catalog.types.machine_learning_product_sort_by._serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
