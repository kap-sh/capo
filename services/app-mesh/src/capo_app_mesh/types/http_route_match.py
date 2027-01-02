"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpRouteMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.http_method
    import capo_app_mesh.types.http_path_match
    import capo_app_mesh.types.http_query_parameters
    import capo_app_mesh.types.http_route_headers
    import capo_app_mesh.types.http_scheme
    import capo_app_mesh.types.listener_port


class HttpRouteMatch(TypedDict, closed=True):
    prefix: NotRequired["str"]
    """<p>Specifies the path to match requests with. This parameter must always start with <code>/</code>, which by itself matches all requests to the virtual service name. You can also match for path-based routing of requests. For example, if your virtual service name is <code>my-service.local</code> and you want the route to match requests to <code>my-service.local/metrics</code>, your prefix should be <code>/metrics</code>.</p>"""
    path: NotRequired["capo_app_mesh.types.http_path_match.HttpPathMatch"]
    """<p>The client request path to match on.</p>"""
    query_parameters: NotRequired[
        "capo_app_mesh.types.http_query_parameters.HttpQueryParameters"
    ]
    """<p>The client request query parameters to match on.</p>"""
    method: NotRequired["capo_app_mesh.types.http_method.HttpMethod"]
    """<p>The client request method to match on. Specify only one.</p>"""
    scheme: NotRequired["capo_app_mesh.types.http_scheme.HttpScheme"]
    """<p>The client request scheme to match on. Specify only one. Applicable only for HTTP2 routes.</p>"""
    headers: NotRequired["capo_app_mesh.types.http_route_headers.HttpRouteHeaders"]
    """<p>The client request headers to match on.</p>"""
    port: NotRequired["capo_app_mesh.types.listener_port.ListenerPort"]
    """<p>The port number to match on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpRouteMatch) -> dict:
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
    if "scheme" in value:
        out["scheme"] = value["scheme"]
    if "headers" in value:
        import capo_app_mesh.types.http_route_headers

        out["headers"] = capo_app_mesh.types.http_route_headers._serialize_json(
            value["headers"]
        )
    if "port" in value:
        out["port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> HttpRouteMatch:
    out: HttpRouteMatch = {}  # type: ignore[typeddict-item]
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
    if data.get("scheme") is not None:
        out["scheme"] = data["scheme"]
    if data.get("headers") is not None:
        import capo_app_mesh.types.http_route_headers

        out["headers"] = capo_app_mesh.types.http_route_headers._deserialize_json(
            data["headers"]
        )
    if data.get("port") is not None:
        out["port"] = data["port"]
    return out
