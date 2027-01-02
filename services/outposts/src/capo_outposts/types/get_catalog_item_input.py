"""Generated from Smithy shape ``com.amazonaws.outposts#GetCatalogItemInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.sku_code


class GetCatalogItemInput(TypedDict, closed=True):
    catalog_item_id: "capo_outposts.types.sku_code.SkuCode"
    """<p>The ID of the catalog item.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCatalogItemInput) -> dict:
    out: dict = {}
    return out
