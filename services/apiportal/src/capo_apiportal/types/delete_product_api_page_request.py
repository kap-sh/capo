"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteProductApiPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_api_page_id
    import capo_apiportal.types.product_id


class DeleteProductApiPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId"
    """The identifier of the API page."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProductApiPageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProductApiPageRequest:
    out: DeleteProductApiPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("productApiPageId") is not None:
        out["product_api_page_id"] = data["productApiPageId"]
    else:
        out["product_api_page_id"] = ""
    return out
