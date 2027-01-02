"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_id


class DeleteProductRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteProductRequest) -> dict:
    out: dict = {}
    return out
