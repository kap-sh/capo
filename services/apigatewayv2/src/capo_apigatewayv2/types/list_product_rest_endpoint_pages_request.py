"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ListProductRestEndpointPagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class ListProductRestEndpointPagesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The maximum number of elements to be returned for this resource.</p>"""
    next_token: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The next page of elements from this collection. Not valid for the last element of the collection.</p>"""
    portal_product_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The portal product identifier.</p>"""
    resource_owner_account_id: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The account ID of the resource owner of the portal product.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListProductRestEndpointPagesRequest) -> dict:
    out: dict = {}
    return out
