"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_ids


class BatchGetVpcEndpointRequest(TypedDict, closed=True):
    ids: "capo_opensearchserverless.types.vpc_endpoint_ids.VpcEndpointIds"
    """<p>A list of VPC endpoint identifiers.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchGetVpcEndpointRequest) -> dict:
    out: dict = {}
    import capo_opensearchserverless.types.vpc_endpoint_ids

    out["ids"] = (
        capo_opensearchserverless.types.vpc_endpoint_ids._serialize_aws_json_1_0(
            value["ids"]
        )
    )
    return out
