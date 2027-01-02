"""Generated from Smithy shape ``com.amazonaws.appmesh#GrpcRouteMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.grpc_route_metadata_list
    import capo_app_mesh.types.listener_port
    import capo_app_mesh.types.method_name
    import capo_app_mesh.types.service_name


class GrpcRouteMatch(TypedDict, closed=True):
    service_name: NotRequired["capo_app_mesh.types.service_name.ServiceName"]
    """<p>The fully qualified domain name for the service to match from the request.</p>"""
    method_name: NotRequired["capo_app_mesh.types.method_name.MethodName"]
    """<p>The method name to match from the request. If you specify a name, you must also specify a <code>serviceName</code>.</p>"""
    metadata: NotRequired[
        "capo_app_mesh.types.grpc_route_metadata_list.GrpcRouteMetadataList"
    ]
    """<p>An object that represents the data to match from the request.</p>"""
    port: NotRequired["capo_app_mesh.types.listener_port.ListenerPort"]
    """<p>The port number to match on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GrpcRouteMatch) -> dict:
    out: dict = {}
    if "service_name" in value:
        out["serviceName"] = value["service_name"]
    if "method_name" in value:
        out["methodName"] = value["method_name"]
    if "metadata" in value:
        import capo_app_mesh.types.grpc_route_metadata_list

        out["metadata"] = capo_app_mesh.types.grpc_route_metadata_list._serialize_json(
            value["metadata"]
        )
    if "port" in value:
        out["port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> GrpcRouteMatch:
    out: GrpcRouteMatch = {}  # type: ignore[typeddict-item]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    if data.get("methodName") is not None:
        out["method_name"] = data["methodName"]
    if data.get("metadata") is not None:
        import capo_app_mesh.types.grpc_route_metadata_list

        out["metadata"] = (
            capo_app_mesh.types.grpc_route_metadata_list._deserialize_json(
                data["metadata"]
            )
        )
    if data.get("port") is not None:
        out["port"] = data["port"]
    return out
