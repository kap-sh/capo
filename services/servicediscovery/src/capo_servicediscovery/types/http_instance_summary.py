"""Generated from Smithy shape ``com.amazonaws.servicediscovery#HttpInstanceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.attributes
    import capo_servicediscovery.types.health_status
    import capo_servicediscovery.types.namespace_name_http
    import capo_servicediscovery.types.resource_id
    import capo_servicediscovery.types.service_name


class HttpInstanceSummary(TypedDict, closed=True):
    instance_id: NotRequired["capo_servicediscovery.types.resource_id.ResourceId"]
    """<p>The ID of an instance that matches the values that you specified in the request.</p>"""
    namespace_name: NotRequired[
        "capo_servicediscovery.types.namespace_name_http.NamespaceNameHttp"
    ]
    """<p>The <code>HttpName</code> name of the namespace. It's found in the <code>HttpProperties</code> member of the <code>Properties</code> member of the namespace.</p>"""
    service_name: NotRequired["capo_servicediscovery.types.service_name.ServiceName"]
    """<p>The name of the service that you specified when you registered the instance.</p>"""
    health_status: NotRequired["capo_servicediscovery.types.health_status.HealthStatus"]
    """<p>If you configured health checking in the service, the current health status of the service instance.</p>"""
    attributes: NotRequired["capo_servicediscovery.types.attributes.Attributes"]
    """<p>If you included any attributes when you registered the instance, the values of those attributes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HttpInstanceSummary:
    out: HttpInstanceSummary = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("NamespaceName") is not None:
        out["namespace_name"] = data["NamespaceName"]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("HealthStatus") is not None:
        import capo_servicediscovery.types.health_status

        out["health_status"] = (
            capo_servicediscovery.types.health_status._deserialize_aws_json_1_1(
                data["HealthStatus"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_servicediscovery.types.attributes

        out["attributes"] = (
            capo_servicediscovery.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> HttpInstanceSummary:
    out: HttpInstanceSummary = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("NamespaceName") is not None:
        out["namespace_name"] = data["NamespaceName"]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("HealthStatus") is not None:
        import capo_servicediscovery.types.health_status

        out["health_status"] = (
            capo_servicediscovery.types.health_status._deserialize_cbor(
                data["HealthStatus"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_servicediscovery.types.attributes

        out["attributes"] = capo_servicediscovery.types.attributes._deserialize_cbor(
            data["Attributes"]
        )
    return out
