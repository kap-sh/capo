"""Generated from Smithy shape ``com.amazonaws.ec2#AssignIpv6AddressesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.ip_prefix_list
    import capo_ec2.types.ipv6_address_list
    import capo_ec2.types.network_interface_id


class AssignIpv6AddressesRequest(TypedDict, closed=True):
    ipv6_prefix_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of IPv6 prefixes that Amazon Web Services automatically assigns to the network interface. You cannot use this option if you use the <code>Ipv6Prefixes</code> option.</p>"""
    ipv6_prefixes: NotRequired["capo_ec2.types.ip_prefix_list.IpPrefixList"]
    """<p>One or more IPv6 prefixes assigned to the network interface. You can't use this option if you use the <code>Ipv6PrefixCount</code> option.</p>"""
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    ipv6_addresses: NotRequired["capo_ec2.types.ipv6_address_list.Ipv6AddressList"]
    """<p>The IPv6 addresses to be assigned to the network interface. You can't use this option if you're specifying a number of IPv6 addresses.</p>"""
    ipv6_address_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of additional IPv6 addresses to assign to the network interface. The specified number of IPv6 addresses are assigned in addition to the existing IPv6 addresses that are already assigned to the network interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range. You can't use this option if specifying specific IPv6 addresses.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssignIpv6AddressesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ipv6_prefix_count" in value:
        pairs.append((f"{key_prefix}Ipv6PrefixCount", str(value["ipv6_prefix_count"])))
    if "ipv6_prefixes" in value:
        import capo_ec2.types.ip_prefix_list

        capo_ec2.types.ip_prefix_list._serialize_ec2_query(
            value["ipv6_prefixes"], pairs, f"{key_prefix}Ipv6Prefix"
        )
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "ipv6_addresses" in value:
        import capo_ec2.types.ipv6_address_list

        capo_ec2.types.ipv6_address_list._serialize_ec2_query(
            value["ipv6_addresses"], pairs, f"{key_prefix}Ipv6Addresses"
        )
    if "ipv6_address_count" in value:
        pairs.append(
            (f"{key_prefix}Ipv6AddressCount", str(value["ipv6_address_count"]))
        )
