"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateRouteResponseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.route_models
    import capo_apigatewayv2.types.route_parameters
    import capo_apigatewayv2.types.selection_expression
    import capo_apigatewayv2.types.selection_key


class UpdateRouteResponseRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    model_selection_expression: NotRequired[
        "capo_apigatewayv2.types.selection_expression.SelectionExpression"
    ]
    """<p>The model selection expression for the route response. Supported only for WebSocket APIs.</p>"""
    response_models: NotRequired["capo_apigatewayv2.types.route_models.RouteModels"]
    """<p>The response models for the route response.</p>"""
    response_parameters: NotRequired[
        "capo_apigatewayv2.types.route_parameters.RouteParameters"
    ]
    """<p>The route response parameters.</p>"""
    route_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The route ID.</p>"""
    route_response_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The route response ID.</p>"""
    route_response_key: NotRequired[
        "capo_apigatewayv2.types.selection_key.SelectionKey"
    ]
    """<p>The route response key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRouteResponseRequest) -> dict:
    out: dict = {}
    if "model_selection_expression" in value:
        out["modelSelectionExpression"] = value["model_selection_expression"]
    if "response_models" in value:
        import capo_apigatewayv2.types.route_models

        out["responseModels"] = capo_apigatewayv2.types.route_models._serialize_json(
            value["response_models"]
        )
    if "response_parameters" in value:
        import capo_apigatewayv2.types.route_parameters

        out["responseParameters"] = (
            capo_apigatewayv2.types.route_parameters._serialize_json(
                value["response_parameters"]
            )
        )
    if "route_response_key" in value:
        out["routeResponseKey"] = value["route_response_key"]
    return out
