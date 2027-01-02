"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfRoute``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.route

__listOfRoute: TypeAlias = list["capo_apigatewayv2.types.route.Route"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfRoute:
    import capo_apigatewayv2.types.route

    out: __listOfRoute = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.route._deserialize_json(item))
    return out
