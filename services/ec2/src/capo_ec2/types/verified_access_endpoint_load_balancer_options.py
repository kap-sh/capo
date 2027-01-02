"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointLoadBalancerOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_port_range_list
    import capo_ec2.types.verified_access_endpoint_protocol
    import capo_ec2.types.verified_access_endpoint_subnet_id_list


class VerifiedAccessEndpointLoadBalancerOptions(TypedDict, closed=True):
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The IP protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The IP port number.</p>"""
    load_balancer_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The ARN of the load balancer.</p>"""
    subnet_ids: NotRequired[
        "capo_ec2.types.verified_access_endpoint_subnet_id_list.VerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets.</p>"""
    port_ranges: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_range_list.VerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointLoadBalancerOptions:
    out: VerifiedAccessEndpointLoadBalancerOptions = {}  # type: ignore[typeddict-item]
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        import capo_ec2.types.verified_access_endpoint_protocol

        out["protocol"] = (
            capo_ec2.types.verified_access_endpoint_protocol._deserialize_ec2_query(
                child_protocol
            )
        )
    child_port = el.find("port")
    if child_port is not None:
        out["port"] = int(child_port.text or "")
    child_load_balancer_arn = el.find("loadBalancerArn")
    if child_load_balancer_arn is not None:
        out["load_balancer_arn"] = str(child_load_balancer_arn.text or "")
    child_subnet_ids = el.find("subnetIdSet")
    if child_subnet_ids is not None:
        import capo_ec2.types.verified_access_endpoint_subnet_id_list

        out["subnet_ids"] = (
            capo_ec2.types.verified_access_endpoint_subnet_id_list._deserialize_ec2_query(
                child_subnet_ids
            )
        )
    child_port_ranges = el.find("portRangeSet")
    if child_port_ranges is not None:
        import capo_ec2.types.verified_access_endpoint_port_range_list

        out["port_ranges"] = (
            capo_ec2.types.verified_access_endpoint_port_range_list._deserialize_ec2_query(
                child_port_ranges
            )
        )
    return out
