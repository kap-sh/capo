"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_id


class DeleteProductRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProductRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProductRequest:
    out: DeleteProductRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    return out
