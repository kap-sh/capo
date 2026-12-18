"""Generated from Smithy shape ``com.amazonaws.apiportal#UpdateProductPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.display_content
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_page_id


class UpdateProductPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_page_id: "capo_apiportal.types.product_page_id.ProductPageId"
    """The identifier of the product page."""
    display_content: NotRequired["capo_apiportal.types.display_content.DisplayContent"]
    """The new title and body of the page. Omit it to keep the current content."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProductPageRequest) -> dict:
    out: dict = {}
    if "display_content" in value:
        import capo_apiportal.types.display_content

        out["displayContent"] = capo_apiportal.types.display_content.serialize_json(
            value["display_content"]
        )
    return out


def deserialize_json(data: dict) -> UpdateProductPageRequest:
    out: UpdateProductPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("productPageId") is not None:
        out["product_page_id"] = data["productPageId"]
    else:
        out["product_page_id"] = ""
    if data.get("displayContent") is not None:
        import capo_apiportal.types.display_content

        out["display_content"] = capo_apiportal.types.display_content.deserialize_json(
            data["displayContent"]
        )
    return out
