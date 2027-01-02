"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateRouteResponseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.route_models
    import capo_apigatewayv2.types.route_parameters
    import capo_apigatewayv2.types.selection_expression
    import capo_apigatewayv2.types.selection_key


class UpdateRouteResponseResponse(TypedDict, closed=True):
    model_selection_expression: NotRequired[
        "capo_apigatewayv2.types.selection_expression.SelectionExpression"
    ]
    """<p>Represents the model selection expression of a route response. Supported only for WebSocket APIs.</p>"""
    response_models: NotRequired["capo_apigatewayv2.types.route_models.RouteModels"]
    """<p>Represents the response models of a route response.</p>"""
    response_parameters: NotRequired[
        "capo_apigatewayv2.types.route_parameters.RouteParameters"
    ]
    """<p>Represents the response parameters of a route response.</p>"""
    route_response_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>Represents the identifier of a route response.</p>"""
    route_response_key: NotRequired[
        "capo_apigatewayv2.types.selection_key.SelectionKey"
    ]
    """<p>Represents the route response key of a route response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRouteResponseResponse:
    out: UpdateRouteResponseResponse = {}  # type: ignore[typeddict-item]
    if data.get("modelSelectionExpression") is not None:
        out["model_selection_expression"] = data["modelSelectionExpression"]
    if data.get("responseModels") is not None:
        import capo_apigatewayv2.types.route_models

        out["response_models"] = capo_apigatewayv2.types.route_models._deserialize_json(
            data["responseModels"]
        )
    if data.get("responseParameters") is not None:
        import capo_apigatewayv2.types.route_parameters

        out["response_parameters"] = (
            capo_apigatewayv2.types.route_parameters._deserialize_json(
                data["responseParameters"]
            )
        )
    if data.get("routeResponseId") is not None:
        out["route_response_id"] = data["routeResponseId"]
    if data.get("routeResponseKey") is not None:
        out["route_response_key"] = data["routeResponseKey"]
    return out
