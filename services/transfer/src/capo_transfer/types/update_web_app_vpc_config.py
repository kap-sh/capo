"""Generated from Smithy shape ``com.amazonaws.transfer#UpdateWebAppVpcConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.subnet_ids
    import capo_transfer.types.web_app_vpc_endpoint_ip_address_type


class UpdateWebAppVpcConfig(TypedDict, closed=True):
    subnet_ids: NotRequired["capo_transfer.types.subnet_ids.SubnetIds"]
    """<p>The list of subnet IDs within the VPC where the web app endpoint should be deployed during the update operation.</p>"""
    ip_address_type: NotRequired[
        "capo_transfer.types.web_app_vpc_endpoint_ip_address_type.WebAppVpcEndpointIpAddressType"
    ]
    """<p>The IP address type for the web app's VPC endpoint. This determines whether the endpoint is accessible over IPv4 only, or over both IPv4 and IPv6.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateWebAppVpcConfig) -> dict:
    out: dict = {}
    if "subnet_ids" in value:
        import capo_transfer.types.subnet_ids

        out["SubnetIds"] = capo_transfer.types.subnet_ids._serialize_aws_json_1_1(
            value["subnet_ids"]
        )
    if "ip_address_type" in value:
        import capo_transfer.types.web_app_vpc_endpoint_ip_address_type

        out["IpAddressType"] = (
            capo_transfer.types.web_app_vpc_endpoint_ip_address_type._serialize_aws_json_1_1(
                value["ip_address_type"]
            )
        )
    return out
