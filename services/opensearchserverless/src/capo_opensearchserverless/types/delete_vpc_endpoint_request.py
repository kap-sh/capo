"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#DeleteVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.client_token
    import capo_opensearchserverless.types.vpc_endpoint_id


class DeleteVpcEndpointRequest(TypedDict, closed=True):
    id: "capo_opensearchserverless.types.vpc_endpoint_id.VpcEndpointId"
    """<p>The VPC endpoint identifier.</p>"""
    client_token: NotRequired[
        "capo_opensearchserverless.types.client_token.ClientToken"
    ]
    """<p>Unique, case-sensitive identifier to ensure idempotency of the request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteVpcEndpointRequest) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
