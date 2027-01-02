"""Generated from Smithy shape ``com.amazonaws.servicediscovery#UpdateHttpNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.arn
    import capo_servicediscovery.types.http_namespace_change
    import capo_servicediscovery.types.resource_id


class UpdateHttpNamespaceRequest(TypedDict, closed=True):
    id: "capo_servicediscovery.types.arn.Arn"
    """<p>The ID or Amazon Resource Name (ARN) of the namespace that you want to update.</p>"""
    updater_request_id: NotRequired[
        "capo_servicediscovery.types.resource_id.ResourceId"
    ]
    """<p>A unique string that identifies the request and that allows failed <code>UpdateHttpNamespace</code> requests to be retried without the risk of running the operation twice. <code>UpdaterRequestId</code> can be any unique string (for example, a date/timestamp).</p>"""
    namespace: "capo_servicediscovery.types.http_namespace_change.HttpNamespaceChange"
    """<p>Updated properties for the the HTTP namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateHttpNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "updater_request_id" in value:
        out["UpdaterRequestId"] = value["updater_request_id"]
    import capo_servicediscovery.types.http_namespace_change

    out["Namespace"] = (
        capo_servicediscovery.types.http_namespace_change._serialize_aws_json_1_1(
            value["namespace"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateHttpNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    if "updater_request_id" in value:
        out["UpdaterRequestId"] = value["updater_request_id"]
    import capo_servicediscovery.types.http_namespace_change

    out["Namespace"] = (
        capo_servicediscovery.types.http_namespace_change._serialize_cbor(
            value["namespace"]
        )
    )
    return out
