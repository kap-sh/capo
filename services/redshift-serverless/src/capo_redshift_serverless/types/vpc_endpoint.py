"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#VpcEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.network_interface_list


class VpcEndpoint(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired["str"]
    """<p>The connection endpoint ID for connecting to Amazon Redshift Serverless.</p>"""
    vpc_id: NotRequired["str"]
    """<p>The VPC identifier that the endpoint is associated with.</p>"""
    network_interfaces: NotRequired[
        "capo_redshift_serverless.types.network_interface_list.NetworkInterfaceList"
    ]
    """<p>One or more network interfaces of the endpoint. Also known as an interface endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VpcEndpoint:
    out: VpcEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("networkInterfaces") is not None:
        import capo_redshift_serverless.types.network_interface_list

        out["network_interfaces"] = (
            capo_redshift_serverless.types.network_interface_list._deserialize_aws_json_1_1(
                data["networkInterfaces"]
            )
        )
    return out
