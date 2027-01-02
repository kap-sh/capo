"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpGatewayRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.http_gateway_route_action
    import capo_app_mesh.types.http_gateway_route_match


class HttpGatewayRoute(TypedDict, closed=True):
    match: "capo_app_mesh.types.http_gateway_route_match.HttpGatewayRouteMatch"
    """<p>An object that represents the criteria for determining a request match.</p>"""
    action: "capo_app_mesh.types.http_gateway_route_action.HttpGatewayRouteAction"
    """<p>An object that represents the action to take if a match is determined.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpGatewayRoute) -> dict:
    out: dict = {}
    import capo_app_mesh.types.http_gateway_route_match

    out["match"] = capo_app_mesh.types.http_gateway_route_match._serialize_json(
        value["match"]
    )
    import capo_app_mesh.types.http_gateway_route_action

    out["action"] = capo_app_mesh.types.http_gateway_route_action._serialize_json(
        value["action"]
    )
    return out


def _deserialize_json(data: dict) -> HttpGatewayRoute:
    out: HttpGatewayRoute = {}  # type: ignore[typeddict-item]
    if data.get("match") is not None:
        import capo_app_mesh.types.http_gateway_route_match

        out["match"] = capo_app_mesh.types.http_gateway_route_match._deserialize_json(
            data["match"]
        )
    else:
        raise DeserializationError("HttpGatewayRoute.match required")
    if data.get("action") is not None:
        import capo_app_mesh.types.http_gateway_route_action

        out["action"] = capo_app_mesh.types.http_gateway_route_action._deserialize_json(
            data["action"]
        )
    else:
        raise DeserializationError("HttpGatewayRoute.action required")
    return out
