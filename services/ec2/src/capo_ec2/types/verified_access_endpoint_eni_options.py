"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessEndpointEniOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.verified_access_endpoint_port_number
    import capo_ec2.types.verified_access_endpoint_port_range_list
    import capo_ec2.types.verified_access_endpoint_protocol


class VerifiedAccessEndpointEniOptions(TypedDict, closed=True):
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    protocol: NotRequired[
        "capo_ec2.types.verified_access_endpoint_protocol.VerifiedAccessEndpointProtocol"
    ]
    """<p>The IP protocol.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The IP port number.</p>"""
    port_ranges: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_range_list.VerifiedAccessEndpointPortRangeList"
    ]
    """<p>The port ranges.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessEndpointEniOptions:
    out: VerifiedAccessEndpointEniOptions = {}  # type: ignore[typeddict-item]
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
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
    child_port_ranges = el.find("portRangeSet")
    if child_port_ranges is not None:
        import capo_ec2.types.verified_access_endpoint_port_range_list

        out["port_ranges"] = (
            capo_ec2.types.verified_access_endpoint_port_range_list._deserialize_ec2_query(
                child_port_ranges
            )
        )
    return out
