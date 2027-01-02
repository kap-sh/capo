"""Generated from Smithy shape ``com.amazonaws.odb#ServiceNetworkEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.vpc_endpoint_type


class ServiceNetworkEndpoint(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired["str"]
    """<p>The identifier of the VPC endpoint.</p>"""
    vpc_endpoint_type: NotRequired["capo_odb.types.vpc_endpoint_type.VpcEndpointType"]
    """<p>The type of the VPC endpoint.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ServiceNetworkEndpoint:
    out: ServiceNetworkEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    if data.get("vpcEndpointType") is not None:
        import capo_odb.types.vpc_endpoint_type

        out["vpc_endpoint_type"] = (
            capo_odb.types.vpc_endpoint_type._deserialize_aws_json_1_0(
                data["vpcEndpointType"]
            )
        )
    return out
