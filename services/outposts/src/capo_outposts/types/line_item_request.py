"""Generated from Smithy shape ``com.amazonaws.outposts#LineItemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.line_item_quantity
    import capo_outposts.types.sku_code


class LineItemRequest(TypedDict, closed=True):
    catalog_item_id: NotRequired["capo_outposts.types.sku_code.SkuCode"]
    """<p>The ID of the catalog item.</p>"""
    quantity: NotRequired["capo_outposts.types.line_item_quantity.LineItemQuantity"]
    """<p>The quantity of a line item request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LineItemRequest) -> dict:
    out: dict = {}
    if "catalog_item_id" in value:
        out["CatalogItemId"] = value["catalog_item_id"]
    if "quantity" in value:
        out["Quantity"] = value["quantity"]
    return out
