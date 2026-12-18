"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ListPortalProductsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class ListPortalProductsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The maximum number of elements to be returned for this resource.</p>"""
    next_token: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The next page of elements from this collection. Not valid for the last element of the collection.</p>"""
    resource_owner: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The resource owner of the portal product.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPortalProductsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPortalProductsRequest:
    out: ListPortalProductsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ResourceOwner") is not None:
        out["resource_owner"] = data["ResourceOwner"]
    return out
