"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_details
    import capo_opensearchserverless.types.vpc_endpoint_error_details


class BatchGetVpcEndpointResponse(TypedDict, closed=True):
    vpc_endpoint_details: NotRequired[
        "capo_opensearchserverless.types.vpc_endpoint_details.VpcEndpointDetails"
    ]
    """<p>Details about the specified VPC endpoint.</p>"""
    vpc_endpoint_error_details: NotRequired[
        "capo_opensearchserverless.types.vpc_endpoint_error_details.VpcEndpointErrorDetails"
    ]
    """<p>Error information for a failed request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetVpcEndpointResponse:
    out: BatchGetVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcEndpointDetails") is not None:
        import capo_opensearchserverless.types.vpc_endpoint_details

        out["vpc_endpoint_details"] = (
            capo_opensearchserverless.types.vpc_endpoint_details._deserialize_aws_json_1_0(
                data["vpcEndpointDetails"]
            )
        )
    if data.get("vpcEndpointErrorDetails") is not None:
        import capo_opensearchserverless.types.vpc_endpoint_error_details

        out["vpc_endpoint_error_details"] = (
            capo_opensearchserverless.types.vpc_endpoint_error_details._deserialize_aws_json_1_0(
                data["vpcEndpointErrorDetails"]
            )
        )
    return out
