"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpGatewayRouteMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_hostname_match
    import capo_app_mesh.types.http_gateway_route_headers
    import capo_app_mesh.types.http_method
    import capo_app_mesh.types.http_path_match
    import capo_app_mesh.types.http_query_parameters
    import capo_app_mesh.types.listener_port


class HttpGatewayRouteMatch(TypedDict, closed=True):
    prefix: NotRequired["str"]
    """<p>Specifies the path to match requests with. This parameter must always start with <code>/</code>, which by itself matches all requests to the virtual service name. You can also match for path-based routing of requests. For example, if your virtual service name is <code>my-service.local</code> and you want the route to match requests to <code>my-service.local/metrics</code>, your prefix should be <code>/metrics</code>.</p>"""
    path: NotRequired["capo_app_mesh.types.http_path_match.HttpPathMatch"]
    """<p>The path to match on.</p>"""
    query_parameters: NotRequired[
        "capo_app_mesh.types.http_query_parameters.HttpQueryParameters"
    ]
    """<p>The query parameter to match on.</p>"""
    method: NotRequired["capo_app_mesh.types.http_method.HttpMethod"]
    """<p>The method to match on.</p>"""
    hostname: NotRequired[
        "capo_app_mesh.types.gateway_route_hostname_match.GatewayRouteHostnameMatch"
    ]
    """<p>The host name to match on.</p>"""
    headers: NotRequired[
        "capo_app_mesh.types.http_gateway_route_headers.HttpGatewayRouteHeaders"
    ]
    """<p>The client request headers to match on.</p>"""
    port: NotRequired["capo_app_mesh.types.listener_port.ListenerPort"]
    """<p>The port number to match on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpGatewayRouteMatch) -> dict:
    out: dict = {}
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    if "path" in value:
        import capo_app_mesh.types.http_path_match

        out["path"] = capo_app_mesh.types.http_path_match._serialize_json(value["path"])
    if "query_parameters" in value:
        import capo_app_mesh.types.http_query_parameters

        out["queryParameters"] = (
            capo_app_mesh.types.http_query_parameters._serialize_json(
                value["query_parameters"]
            )
        )
    if "method" in value:
        out["method"] = value["method"]
    if "hostname" in value:
        import capo_app_mesh.types.gateway_route_hostname_match

        out["hostname"] = (
            capo_app_mesh.types.gateway_route_hostname_match._serialize_json(
                value["hostname"]
            )
        )
    if "headers" in value:
        import capo_app_mesh.types.http_gateway_route_headers

        out["headers"] = capo_app_mesh.types.http_gateway_route_headers._serialize_json(
            value["headers"]
        )
    if "port" in value:
        out["port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> HttpGatewayRouteMatch:
    out: HttpGatewayRouteMatch = {}  # type: ignore[typeddict-item]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    if data.get("path") is not None:
        import capo_app_mesh.types.http_path_match

        out["path"] = capo_app_mesh.types.http_path_match._deserialize_json(
            data["path"]
        )
    if data.get("queryParameters") is not None:
        import capo_app_mesh.types.http_query_parameters

        out["query_parameters"] = (
            capo_app_mesh.types.http_query_parameters._deserialize_json(
                data["queryParameters"]
            )
        )
    if data.get("method") is not None:
        out["method"] = data["method"]
    if data.get("hostname") is not None:
        import capo_app_mesh.types.gateway_route_hostname_match

        out["hostname"] = (
            capo_app_mesh.types.gateway_route_hostname_match._deserialize_json(
                data["hostname"]
            )
        )
    if data.get("headers") is not None:
        import capo_app_mesh.types.http_gateway_route_headers

        out["headers"] = (
            capo_app_mesh.types.http_gateway_route_headers._deserialize_json(
                data["headers"]
            )
        )
    if data.get("port") is not None:
        out["port"] = data["port"]
    return out
