"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpGatewayRouteRewrite``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_hostname_rewrite
    import capo_app_mesh.types.http_gateway_route_path_rewrite
    import capo_app_mesh.types.http_gateway_route_prefix_rewrite


class HttpGatewayRouteRewrite(TypedDict, closed=True):
    prefix: NotRequired[
        "capo_app_mesh.types.http_gateway_route_prefix_rewrite.HttpGatewayRoutePrefixRewrite"
    ]
    """<p>The specified beginning characters to rewrite.</p>"""
    path: NotRequired[
        "capo_app_mesh.types.http_gateway_route_path_rewrite.HttpGatewayRoutePathRewrite"
    ]
    """<p>The path to rewrite.</p>"""
    hostname: NotRequired[
        "capo_app_mesh.types.gateway_route_hostname_rewrite.GatewayRouteHostnameRewrite"
    ]
    """<p>The host name to rewrite.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpGatewayRouteRewrite) -> dict:
    out: dict = {}
    if "prefix" in value:
        import capo_app_mesh.types.http_gateway_route_prefix_rewrite

        out["prefix"] = (
            capo_app_mesh.types.http_gateway_route_prefix_rewrite._serialize_json(
                value["prefix"]
            )
        )
    if "path" in value:
        import capo_app_mesh.types.http_gateway_route_path_rewrite

        out["path"] = (
            capo_app_mesh.types.http_gateway_route_path_rewrite._serialize_json(
                value["path"]
            )
        )
    if "hostname" in value:
        import capo_app_mesh.types.gateway_route_hostname_rewrite

        out["hostname"] = (
            capo_app_mesh.types.gateway_route_hostname_rewrite._serialize_json(
                value["hostname"]
            )
        )
    return out


def _deserialize_json(data: dict) -> HttpGatewayRouteRewrite:
    out: HttpGatewayRouteRewrite = {}  # type: ignore[typeddict-item]
    if data.get("prefix") is not None:
        import capo_app_mesh.types.http_gateway_route_prefix_rewrite

        out["prefix"] = (
            capo_app_mesh.types.http_gateway_route_prefix_rewrite._deserialize_json(
                data["prefix"]
            )
        )
    if data.get("path") is not None:
        import capo_app_mesh.types.http_gateway_route_path_rewrite

        out["path"] = (
            capo_app_mesh.types.http_gateway_route_path_rewrite._deserialize_json(
                data["path"]
            )
        )
    if data.get("hostname") is not None:
        import capo_app_mesh.types.gateway_route_hostname_rewrite

        out["hostname"] = (
            capo_app_mesh.types.gateway_route_hostname_rewrite._deserialize_json(
                data["hostname"]
            )
        )
    return out
