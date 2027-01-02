"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#VpcEndpointSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_summary

VpcEndpointSummaries: TypeAlias = list[
    "capo_opensearchserverless.types.vpc_endpoint_summary.VpcEndpointSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VpcEndpointSummaries:
    import capo_opensearchserverless.types.vpc_endpoint_summary

    out: VpcEndpointSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.vpc_endpoint_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
