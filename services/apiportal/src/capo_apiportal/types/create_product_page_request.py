"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateProductPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.display_content
    import capo_apiportal.types.product_id
    import capo_apiportal.types.tags


class CreateProductPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    display_content: "capo_apiportal.types.display_content.DisplayContent"
    """The title and body of the page."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProductPageRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.display_content

    out["displayContent"] = capo_apiportal.types.display_content._serialize_json(
        value["display_content"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
