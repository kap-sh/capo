"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#Sort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.sort_by
    import capo_marketplace_catalog.types.sort_order


class Sort(TypedDict, closed=True):
    sort_by: NotRequired["capo_marketplace_catalog.types.sort_by.SortBy"]
    """<p>For <code>ListEntities</code>, supported attributes include <code>LastModifiedDate</code> (default) and <code>EntityId</code>. In addition to <code>LastModifiedDate</code> and <code>EntityId</code>, each <code>EntityType</code> might support additional fields.</p> <p>For <code>ListChangeSets</code>, supported attributes include <code>StartTime</code> and <code>EndTime</code>.</p>"""
    sort_order: NotRequired["capo_marketplace_catalog.types.sort_order.SortOrder"]
    """<p>The sorting order. Can be <code>ASCENDING</code> or <code>DESCENDING</code>. The default value is <code>DESCENDING</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Sort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        out["SortBy"] = value["sort_by"]
    if "sort_order" in value:
        import capo_marketplace_catalog.types.sort_order

        out["SortOrder"] = capo_marketplace_catalog.types.sort_order._serialize_json(
            value["sort_order"]
        )
    return out
