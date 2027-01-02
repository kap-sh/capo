"""Generated from Smithy shape ``com.amazonaws.appmesh#GatewayRouteTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_virtual_service
    import capo_app_mesh.types.listener_port


class GatewayRouteTarget(TypedDict, closed=True):
    virtual_service: (
        "capo_app_mesh.types.gateway_route_virtual_service.GatewayRouteVirtualService"
    )
    """<p>An object that represents a virtual service gateway route target.</p>"""
    port: NotRequired["capo_app_mesh.types.listener_port.ListenerPort"]
    """<p>The port number of the gateway route target.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GatewayRouteTarget) -> dict:
    out: dict = {}
    import capo_app_mesh.types.gateway_route_virtual_service

    out["virtualService"] = (
        capo_app_mesh.types.gateway_route_virtual_service._serialize_json(
            value["virtual_service"]
        )
    )
    if "port" in value:
        out["port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> GatewayRouteTarget:
    out: GatewayRouteTarget = {}  # type: ignore[typeddict-item]
    if data.get("virtualService") is not None:
        import capo_app_mesh.types.gateway_route_virtual_service

        out["virtual_service"] = (
            capo_app_mesh.types.gateway_route_virtual_service._deserialize_json(
                data["virtualService"]
            )
        )
    else:
        raise DeserializationError("GatewayRouteTarget.virtual_service required")
    if data.get("port") is not None:
        out["port"] = data["port"]
    return out
