"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpGatewayRoutePrefixRewrite``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.default_gateway_route_rewrite
    import capo_app_mesh.types.http_gateway_route_prefix


class HttpGatewayRoutePrefixRewrite(TypedDict, closed=True):
    default_prefix: NotRequired[
        "capo_app_mesh.types.default_gateway_route_rewrite.DefaultGatewayRouteRewrite"
    ]
    """<p>The default prefix used to replace the incoming route prefix when rewritten.</p>"""
    value: NotRequired[
        "capo_app_mesh.types.http_gateway_route_prefix.HttpGatewayRoutePrefix"
    ]
    """<p>The value used to replace the incoming route prefix when rewritten.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpGatewayRoutePrefixRewrite) -> dict:
    out: dict = {}
    if "default_prefix" in value:
        out["defaultPrefix"] = value["default_prefix"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> HttpGatewayRoutePrefixRewrite:
    out: HttpGatewayRoutePrefixRewrite = {}  # type: ignore[typeddict-item]
    if data.get("defaultPrefix") is not None:
        out["default_prefix"] = data["defaultPrefix"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
