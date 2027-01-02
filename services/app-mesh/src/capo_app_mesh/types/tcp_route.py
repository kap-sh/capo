"""Generated from Smithy shape ``com.amazonaws.appmesh#TcpRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.tcp_route_action
    import capo_app_mesh.types.tcp_route_match
    import capo_app_mesh.types.tcp_timeout


class TcpRoute(TypedDict, closed=True):
    action: "capo_app_mesh.types.tcp_route_action.TcpRouteAction"
    """<p>The action to take if a match is determined.</p>"""
    timeout: NotRequired["capo_app_mesh.types.tcp_timeout.TcpTimeout"]
    """<p>An object that represents types of timeouts. </p>"""
    match: NotRequired["capo_app_mesh.types.tcp_route_match.TcpRouteMatch"]
    """<p>An object that represents the criteria for determining a request match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TcpRoute) -> dict:
    out: dict = {}
    import capo_app_mesh.types.tcp_route_action

    out["action"] = capo_app_mesh.types.tcp_route_action._serialize_json(
        value["action"]
    )
    if "timeout" in value:
        import capo_app_mesh.types.tcp_timeout

        out["timeout"] = capo_app_mesh.types.tcp_timeout._serialize_json(
            value["timeout"]
        )
    if "match" in value:
        import capo_app_mesh.types.tcp_route_match

        out["match"] = capo_app_mesh.types.tcp_route_match._serialize_json(
            value["match"]
        )
    return out


def _deserialize_json(data: dict) -> TcpRoute:
    out: TcpRoute = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_app_mesh.types.tcp_route_action

        out["action"] = capo_app_mesh.types.tcp_route_action._deserialize_json(
            data["action"]
        )
    else:
        raise DeserializationError("TcpRoute.action required")
    if data.get("timeout") is not None:
        import capo_app_mesh.types.tcp_timeout

        out["timeout"] = capo_app_mesh.types.tcp_timeout._deserialize_json(
            data["timeout"]
        )
    if data.get("match") is not None:
        import capo_app_mesh.types.tcp_route_match

        out["match"] = capo_app_mesh.types.tcp_route_match._deserialize_json(
            data["match"]
        )
    return out
