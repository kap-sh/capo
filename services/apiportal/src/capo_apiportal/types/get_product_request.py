"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.product_id


class GetProductRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    resource_owner_account_id: NotRequired["capo_apiportal.types.account_id.AccountId"]
    """The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account."""


# --- restJson1 ser/de ---
def serialize_json(value: GetProductRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProductRequest:
    out: GetProductRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("resourceOwnerAccountId") is not None:
        out["resource_owner_account_id"] = data["resourceOwnerAccountId"]
    return out
