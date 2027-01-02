"""Generated from Smithy shape ``com.amazonaws.ec2#AssignIpv6AddressesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ip_prefix_list
    import capo_ec2.types.ipv6_address_list
    import capo_ec2.types.string


class AssignIpv6AddressesResult(TypedDict, closed=True):
    assigned_ipv6_addresses: NotRequired[
        "capo_ec2.types.ipv6_address_list.Ipv6AddressList"
    ]
    """<p>The new IPv6 addresses assigned to the network interface. Existing IPv6 addresses that were assigned to the network interface before the request are not included.</p>"""
    assigned_ipv6_prefixes: NotRequired["capo_ec2.types.ip_prefix_list.IpPrefixList"]
    """<p>The IPv6 prefixes that are assigned to the network interface.</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssignIpv6AddressesResult:
    out: AssignIpv6AddressesResult = {}  # type: ignore[typeddict-item]
    child_assigned_ipv6_addresses = el.find("assignedIpv6Addresses")
    if child_assigned_ipv6_addresses is not None:
        import capo_ec2.types.ipv6_address_list

        out["assigned_ipv6_addresses"] = (
            capo_ec2.types.ipv6_address_list._deserialize_ec2_query(
                child_assigned_ipv6_addresses
            )
        )
    child_assigned_ipv6_prefixes = el.find("assignedIpv6PrefixSet")
    if child_assigned_ipv6_prefixes is not None:
        import capo_ec2.types.ip_prefix_list

        out["assigned_ipv6_prefixes"] = (
            capo_ec2.types.ip_prefix_list._deserialize_ec2_query(
                child_assigned_ipv6_prefixes
            )
        )
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    return out
