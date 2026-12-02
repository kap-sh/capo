"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteProductPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_page_id


class DeleteProductPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_page_id: "capo_apiportal.types.product_page_id.ProductPageId"
    """The identifier of the product page."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProductPageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProductPageRequest:
    out: DeleteProductPageRequest = {}  # type: ignore[typeddict-item]
    return out
