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
def serialize_json(value: UpdateRouteResponseRequest) -> dict:
    out: dict = {}
    if "model_selection_expression" in value:
        out["modelSelectionExpression"] = value["model_selection_expression"]
    if "response_models" in value:
        import capo_apigatewayv2.types.route_models

        out["responseModels"] = capo_apigatewayv2.types.route_models.serialize_json(
            value["response_models"]
        )
    if "response_parameters" in value:
        import capo_apigatewayv2.types.route_parameters

        out["responseParameters"] = (
            capo_apigatewayv2.types.route_parameters.serialize_json(
                value["response_parameters"]
            )
        )
    if "route_response_key" in value:
        out["routeResponseKey"] = value["route_response_key"]
    return out


def deserialize_json(data: dict) -> UpdateRouteResponseRequest:
    out: UpdateRouteResponseRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApiId") is not None:
        out["api_id"] = data["ApiId"]
    else:
        out["api_id"] = ""
    if data.get("modelSelectionExpression") is not None:
        out["model_selection_expression"] = data["modelSelectionExpression"]
    if data.get("responseModels") is not None:
        import capo_apigatewayv2.types.route_models

        out["response_models"] = capo_apigatewayv2.types.route_models.deserialize_json(
            data["responseModels"]
        )
    if data.get("responseParameters") is not None:
        import capo_apigatewayv2.types.route_parameters

        out["response_parameters"] = (
            capo_apigatewayv2.types.route_parameters.deserialize_json(
                data["responseParameters"]
            )
        )
    if data.get("RouteId") is not None:
        out["route_id"] = data["RouteId"]
    else:
        out["route_id"] = ""
    if data.get("RouteResponseId") is not None:
        out["route_response_id"] = data["RouteResponseId"]
    else:
        out["route_response_id"] = ""
    if data.get("routeResponseKey") is not None:
        out["route_response_key"] = data["routeResponseKey"]
    return out
