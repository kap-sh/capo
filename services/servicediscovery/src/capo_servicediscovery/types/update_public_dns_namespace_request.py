"""Generated from Smithy shape ``com.amazonaws.servicediscovery#UpdatePublicDnsNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.arn
    import capo_servicediscovery.types.public_dns_namespace_change
    import capo_servicediscovery.types.resource_id


class UpdatePublicDnsNamespaceRequest(TypedDict, closed=True):
    id: "capo_servicediscovery.types.arn.Arn"
    """<p>The ID or Amazon Resource Name (ARN) of the namespace being updated.</p>"""
    updater_request_id: NotRequired[
        "capo_servicediscovery.types.resource_id.ResourceId"
    ]
    """<p>A unique string that identifies the request and that allows failed <code>UpdatePublicDnsNamespace</code> requests to be retried without the risk of running the operation twice. <code>UpdaterRequestId</code> can be any unique string (for example, a date/timestamp).</p>"""
    namespace: "capo_servicediscovery.types.public_dns_namespace_change.PublicDnsNamespaceChange"
    """<p>Updated properties for the public DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdatePublicDnsNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "updater_request_id" in value:
        out["UpdaterRequestId"] = value["updater_request_id"]
    import capo_servicediscovery.types.public_dns_namespace_change

    out["Namespace"] = (
        capo_servicediscovery.types.public_dns_namespace_change._serialize_aws_json_1_1(
            value["namespace"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePublicDnsNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "updater_request_id" in value:
        out["UpdaterRequestId"] = value["updater_request_id"]
    import capo_servicediscovery.types.public_dns_namespace_change

    out["Namespace"] = (
        capo_servicediscovery.types.public_dns_namespace_change._serialize_cbor(
            value["namespace"]
        )
    )
    return out
