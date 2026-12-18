"""Generated from Smithy shape ``com.amazonaws.apiportal#GetProductApiPageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.product_api_page_id
    import capo_apiportal.types.product_id


class GetProductApiPageRequest(TypedDict, closed=True):
    product_id: "capo_apiportal.types.product_id.ProductId"
    """The identifier of the product."""
    product_api_page_id: "capo_apiportal.types.product_api_page_id.ProductApiPageId"
    """The identifier of the API page."""
    resource_owner_account_id: NotRequired["capo_apiportal.types.account_id.AccountId"]
    """The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account."""
    include_raw_display_content: NotRequired["bool"]
    """Set to `true` to also return the page body in `rawDisplayContent`."""


# --- restJson1 ser/de ---
def serialize_json(value: GetProductApiPageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProductApiPageRequest:
    out: GetProductApiPageRequest = {}  # type: ignore[typeddict-item]
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("productApiPageId") is not None:
        out["product_api_page_id"] = data["productApiPageId"]
    else:
        out["product_api_page_id"] = ""
    if data.get("resourceOwnerAccountId") is not None:
        out["resource_owner_account_id"] = data["resourceOwnerAccountId"]
    if data.get("includeRawDisplayContent") is not None:
        out["include_raw_display_content"] = data["includeRawDisplayContent"]
    return out
