"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfRouteResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.route_response

__listOfRouteResponse: TypeAlias = list[
    "capo_apigatewayv2.types.route_response.RouteResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRouteResponse:
    import capo_apigatewayv2.types.route_response

    out: __listOfRouteResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.route_response._deserialize_json(item))
    return out
