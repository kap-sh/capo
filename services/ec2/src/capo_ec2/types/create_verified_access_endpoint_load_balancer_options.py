"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessEndpointLoadBalancerOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.create_verified_access_endpoint_port_range_list
    import capo_ec2.types.create_verified_access_endpoint_subnet_id_list
    import capo_ec2.types.load_balancer_arn
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_protocol


class CreateVerifiedAccessEndpointLoadBalancerOptions(TypedDict, closed=True):
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The IP protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The IP port number.</p>"""
    load_balancer_arn: NotRequired["capo_ec2.types.load_balancer_arn.LoadBalancerArn"]
    """<p>The ARN of the load balancer.</p>"""
    subnet_ids: NotRequired[
        "capo_ec2.types.create_verified_access_endpoint_subnet_id_list.CreateVerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets. You can specify only one subnet per Availability Zone.</p>"""
    port_ranges: NotRequired[
        "capo_ec2.types.create_verified_access_endpoint_port_range_list.CreateVerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessEndpointLoadBalancerOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "protocol" in value:
        import capo_ec2.types.verified_access_endpoint_protocol

        capo_ec2.types.verified_access_endpoint_protocol._serialize_ec2_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "load_balancer_arn" in value:
        pairs.append((f"{key_prefix}LoadBalancerArn", str(value["load_balancer_arn"])))
    if "subnet_ids" in value:
        import capo_ec2.types.create_verified_access_endpoint_subnet_id_list

        capo_ec2.types.create_verified_access_endpoint_subnet_id_list._serialize_ec2_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetId"
        )
    if "port_ranges" in value:
        import capo_ec2.types.create_verified_access_endpoint_port_range_list

        capo_ec2.types.create_verified_access_endpoint_port_range_list._serialize_ec2_query(
            value["port_ranges"], pairs, f"{key_prefix}PortRange"
        )
