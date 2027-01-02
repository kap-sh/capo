"""Generated from Smithy shape ``com.amazonaws.servicediscovery#DeleteNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.arn


class DeleteNamespaceRequest(TypedDict, closed=True):
    id: "capo_servicediscovery.types.arn.Arn"
    """<p>The ID or Amazon Resource Name (ARN) of the namespace that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteNamespaceRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out
