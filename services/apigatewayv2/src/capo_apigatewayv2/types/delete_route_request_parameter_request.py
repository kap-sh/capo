"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteRouteRequestParameterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteRouteRequestParameterRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    request_parameter_key: "capo_apigatewayv2.types.__string.__string"
    """<p>The route request parameter key.</p>"""
    route_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The route ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRouteRequestParameterRequest) -> dict:
    out: dict = {}
    return out
