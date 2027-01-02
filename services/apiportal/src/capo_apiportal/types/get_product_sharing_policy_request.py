"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductSharingPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.product_id


class GetProductSharingPolicyRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProductSharingPolicyRequest) -> dict:
    out: dict = {}
    return out
