"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointCidrOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_port_range_list
    import capo_ec2.types.verified_access_endpoint_protocol
    import capo_ec2.types.verified_access_endpoint_subnet_id_list


class VerifiedAccessEndpointCidrOptions(TypedDict, closed=True):
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The CIDR.</p>"""
    port_ranges: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_range_list.VerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The protocol.</p>"""
    subnet_ids: NotRequired[
        "capo_ec2.types.verified_access_endpoint_subnet_id_list.VerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointCidrOptions:
    out: VerifiedAccessEndpointCidrOptions = {}  # type: ignore[typeddict-item]
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_port_ranges = el.find("portRangeSet")
    if child_port_ranges is not None:
        import capo_ec2.types.verified_access_endpoint_port_range_list

        out["port_ranges"] = (
            capo_ec2.types.verified_access_endpoint_port_range_list._deserialize_ec2_query(
                child_port_ranges
            )
        )
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        import capo_ec2.types.verified_access_endpoint_protocol

        out["protocol"] = (
            capo_ec2.types.verified_access_endpoint_protocol._deserialize_ec2_query(
                child_protocol
            )
        )
    child_subnet_ids = el.find("subnetIdSet")
    if child_subnet_ids is not None:
        import capo_ec2.types.verified_access_endpoint_subnet_id_list

        out["subnet_ids"] = (
            capo_ec2.types.verified_access_endpoint_subnet_id_list._deserialize_ec2_query(
                child_subnet_ids
            )
        )
    return out
