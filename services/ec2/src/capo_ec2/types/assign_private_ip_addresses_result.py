"""Generated from Smithy shape ``com.amazonaws.ec2#AssignPrivateIpAddressesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.assigned_private_ip_address_list
    import capo_ec2.types.ipv4_prefixes_list
    import capo_ec2.types.string


class AssignPrivateIpAddressesResult(TypedDict, closed=True):
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""
    assigned_private_ip_addresses: NotRequired[
        "capo_ec2.types.assigned_private_ip_address_list.AssignedPrivateIpAddressList"
    ]
    """<p>The private IP addresses assigned to the network interface.</p>"""
    assigned_ipv4_prefixes: NotRequired[
        "capo_ec2.types.ipv4_prefixes_list.Ipv4PrefixesList"
    ]
    """<p>The IPv4 prefixes that are assigned to the network interface.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssignPrivateIpAddressesResult:
    out: AssignPrivateIpAddressesResult = {}  # type: ignore[typeddict-item]
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_assigned_private_ip_addresses = el.find("assignedPrivateIpAddressesSet")
    if child_assigned_private_ip_addresses is not None:
        import capo_ec2.types.assigned_private_ip_address_list

        out["assigned_private_ip_addresses"] = (
            capo_ec2.types.assigned_private_ip_address_list._deserialize_ec2_query(
                child_assigned_private_ip_addresses
            )
        )
    child_assigned_ipv4_prefixes = el.find("assignedIpv4PrefixSet")
    if child_assigned_ipv4_prefixes is not None:
        import capo_ec2.types.ipv4_prefixes_list

        out["assigned_ipv4_prefixes"] = (
            capo_ec2.types.ipv4_prefixes_list._deserialize_ec2_query(
                child_assigned_ipv4_prefixes
            )
        )
    return out
