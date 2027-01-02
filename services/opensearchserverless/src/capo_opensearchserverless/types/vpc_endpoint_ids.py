"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#VpcEndpointIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_id

VpcEndpointIds: TypeAlias = list[
    "capo_opensearchserverless.types.vpc_endpoint_id.VpcEndpointId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VpcEndpointIds) -> list:
    return list(value)
