"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#VpcEndpointErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_error_detail

VpcEndpointErrorDetails: TypeAlias = list[
    "capo_opensearchserverless.types.vpc_endpoint_error_detail.VpcEndpointErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VpcEndpointErrorDetails:
    import capo_opensearchserverless.types.vpc_endpoint_error_detail

    out: VpcEndpointErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.vpc_endpoint_error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
