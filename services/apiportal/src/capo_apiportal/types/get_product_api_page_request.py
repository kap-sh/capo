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
    return out
