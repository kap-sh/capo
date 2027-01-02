"""Generated from Smithy shape ``com.amazonaws.outposts#GetCatalogItemOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.catalog_item


class GetCatalogItemOutput(TypedDict, closed=True):
    catalog_item: NotRequired["capo_outposts.types.catalog_item.CatalogItem"]
    """<p>Information about this catalog item.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCatalogItemOutput:
    out: GetCatalogItemOutput = {}  # type: ignore[typeddict-item]
    if data.get("CatalogItem") is not None:
        import capo_outposts.types.catalog_item

        out["catalog_item"] = capo_outposts.types.catalog_item._deserialize_json(
            data["CatalogItem"]
        )
    return out
