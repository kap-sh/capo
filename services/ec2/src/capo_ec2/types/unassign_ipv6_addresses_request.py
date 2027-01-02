"""Generated from Smithy shape ``com.amazonaws.ec2#UnassignIpv6AddressesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ip_prefix_list
    import capo_ec2.types.ipv6_address_list
    import capo_ec2.types.network_interface_id


class UnassignIpv6AddressesRequest(TypedDict, closed=True):
    ipv6_prefixes: NotRequired["capo_ec2.types.ip_prefix_list.IpPrefixList"]
    """<p>The IPv6 prefixes to unassign from the network interface.</p>"""
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    ipv6_addresses: NotRequired["capo_ec2.types.ipv6_address_list.Ipv6AddressList"]
    """<p>The IPv6 addresses to unassign from the network interface.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: UnassignIpv6AddressesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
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
