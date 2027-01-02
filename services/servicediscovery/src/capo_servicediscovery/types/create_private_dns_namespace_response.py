"""Generated from Smithy shape ``com.amazonaws.servicediscovery#CreatePrivateDnsNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.operation_id


class CreatePrivateDnsNamespaceResponse(TypedDict, closed=True):
    operation_id: NotRequired["capo_servicediscovery.types.operation_id.OperationId"]
    """<p>A value that you can use to determine whether the request completed successfully. To get the status of the operation, see <a href="https://docs.aws.amazon.com/cloud-map/latest/api/API_GetOperation.html">GetOperation</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePrivateDnsNamespaceResponse:
    out: CreatePrivateDnsNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreatePrivateDnsNamespaceResponse:
    out: CreatePrivateDnsNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out
