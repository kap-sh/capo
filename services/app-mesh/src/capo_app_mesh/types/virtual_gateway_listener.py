"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualGatewayListener``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_connection_pool
    import capo_app_mesh.types.virtual_gateway_health_check_policy
    import capo_app_mesh.types.virtual_gateway_listener_tls
    import capo_app_mesh.types.virtual_gateway_port_mapping


class VirtualGatewayListener(TypedDict, closed=True):
    health_check: NotRequired[
        "capo_app_mesh.types.virtual_gateway_health_check_policy.VirtualGatewayHealthCheckPolicy"
    ]
    """<p>The health check information for the listener.</p>"""
    port_mapping: (
        "capo_app_mesh.types.virtual_gateway_port_mapping.VirtualGatewayPortMapping"
    )
    """<p>The port mapping information for the listener.</p>"""
    tls: NotRequired[
        "capo_app_mesh.types.virtual_gateway_listener_tls.VirtualGatewayListenerTls"
    ]
    """<p>A reference to an object that represents the Transport Layer Security (TLS) properties for the listener.</p>"""
    connection_pool: NotRequired[
        "capo_app_mesh.types.virtual_gateway_connection_pool.VirtualGatewayConnectionPool"
    ]
    """<p>The connection pool information for the virtual gateway listener.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualGatewayListener) -> dict:
    out: dict = {}
    if "health_check" in value:
        import capo_app_mesh.types.virtual_gateway_health_check_policy

        out["healthCheck"] = (
            capo_app_mesh.types.virtual_gateway_health_check_policy._serialize_json(
                value["health_check"]
            )
        )
    import capo_app_mesh.types.virtual_gateway_port_mapping

    out["portMapping"] = (
        capo_app_mesh.types.virtual_gateway_port_mapping._serialize_json(
            value["port_mapping"]
        )
    )
    if "tls" in value:
        import capo_app_mesh.types.virtual_gateway_listener_tls

        out["tls"] = capo_app_mesh.types.virtual_gateway_listener_tls._serialize_json(
            value["tls"]
        )
    if "connection_pool" in value:
        import capo_app_mesh.types.virtual_gateway_connection_pool

        out["connectionPool"] = (
            capo_app_mesh.types.virtual_gateway_connection_pool._serialize_json(
                value["connection_pool"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VirtualGatewayListener:
    out: VirtualGatewayListener = {}  # type: ignore[typeddict-item]
    if data.get("healthCheck") is not None:
        import capo_app_mesh.types.virtual_gateway_health_check_policy

        out["health_check"] = (
            capo_app_mesh.types.virtual_gateway_health_check_policy._deserialize_json(
                data["healthCheck"]
            )
        )
    if data.get("portMapping") is not None:
        import capo_app_mesh.types.virtual_gateway_port_mapping

        out["port_mapping"] = (
            capo_app_mesh.types.virtual_gateway_port_mapping._deserialize_json(
                data["portMapping"]
            )
        )
    else:
        raise DeserializationError("VirtualGatewayListener.port_mapping required")
    if data.get("tls") is not None:
        import capo_app_mesh.types.virtual_gateway_listener_tls

        out["tls"] = capo_app_mesh.types.virtual_gateway_listener_tls._deserialize_json(
            data["tls"]
        )
    if data.get("connectionPool") is not None:
        import capo_app_mesh.types.virtual_gateway_connection_pool

        out["connection_pool"] = (
            capo_app_mesh.types.virtual_gateway_connection_pool._deserialize_json(
                data["connectionPool"]
            )
        )
    return out
