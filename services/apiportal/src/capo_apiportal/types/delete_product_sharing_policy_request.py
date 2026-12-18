"""Generated from Smithy shape ``com.amazonaws.apiportal#DeleteProductSharingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_id


class DeleteProductSharingPolicyRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProductSharingPolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProductSharingPolicyRequest:
    out: DeleteProductSharingPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    return out
