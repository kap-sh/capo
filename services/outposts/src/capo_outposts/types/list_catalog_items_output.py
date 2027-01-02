"""Generated from Smithy shape ``com.amazonaws.outposts#ListCatalogItemsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.catalog_item_list_definition
    import capo_outposts.types.token


class ListCatalogItemsOutput(TypedDict, closed=True):
    catalog_items: NotRequired[
        "capo_outposts.types.catalog_item_list_definition.CatalogItemListDefinition"
    ]
    """<p>Information about the catalog items.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCatalogItemsOutput:
    out: ListCatalogItemsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CatalogItems") is not None:
        import capo_outposts.types.catalog_item_list_definition

        out["catalog_items"] = (
            capo_outposts.types.catalog_item_list_definition._deserialize_json(
                data["CatalogItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
