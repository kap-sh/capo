"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointLoadBalancerOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.modify_verified_access_endpoint_port_range_list
    import capo_ec2.types.modify_verified_access_endpoint_subnet_id_list
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_protocol


class ModifyVerifiedAccessEndpointLoadBalancerOptions(TypedDict, closed=True):
    subnet_ids: NotRequired[
        "capo_ec2.types.modify_verified_access_endpoint_subnet_id_list.ModifyVerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets.</p>"""
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The IP protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The IP port number.</p>"""
    port_ranges: NotRequired[
        "capo_ec2.types.modify_verified_access_endpoint_port_range_list.ModifyVerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessEndpointLoadBalancerOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_ids" in value:
        import capo_ec2.types.modify_verified_access_endpoint_subnet_id_list

        capo_ec2.types.modify_verified_access_endpoint_subnet_id_list._serialize_ec2_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetId"
        )
    if "protocol" in value:
        import capo_ec2.types.verified_access_endpoint_protocol

        capo_ec2.types.verified_access_endpoint_protocol._serialize_ec2_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "port_ranges" in value:
        import capo_ec2.types.modify_verified_access_endpoint_port_range_list

        capo_ec2.types.modify_verified_access_endpoint_port_range_list._serialize_ec2_query(
            value["port_ranges"], pairs, f"{key_prefix}PortRange"
        )
