"""Generated from Smithy shape ``com.amazonaws.apigateway#GetMethodRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class GetMethodRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    resource_id: "capo_api_gateway.types.string.String"
    """<p>The Resource identifier for the Method resource.</p>"""
    http_method: "capo_api_gateway.types.string.String"
    """<p>Specifies the method request's HTTP method type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMethodRequest) -> dict:
    out: dict = {}
    return out
