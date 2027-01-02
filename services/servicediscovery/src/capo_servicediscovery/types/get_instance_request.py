"""Generated from Smithy shape ``com.amazonaws.servicediscovery#GetInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.arn
    import capo_servicediscovery.types.resource_id


class GetInstanceRequest(TypedDict, closed=True):
    service_id: "capo_servicediscovery.types.arn.Arn"
    """<p>The ID or Amazon Resource Name (ARN) of the service that the instance is associated with. For services created in a shared namespace, specify the service ARN. For more information about shared namespaces, see <a href="https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html">Cross-account Cloud Map namespace sharing</a> in the <i>Cloud Map Developer Guide</i>.</p>"""
    instance_id: "capo_servicediscovery.types.resource_id.ResourceId"
    """<p>The ID of the instance that you want to get information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetInstanceRequest) -> dict:
    out: dict = {}
    out["ServiceId"] = value["service_id"]
    out["InstanceId"] = value["instance_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetInstanceRequest) -> dict:
    out: dict = {}
    out["ServiceId"] = value["service_id"]
    out["InstanceId"] = value["instance_id"]
    return out
