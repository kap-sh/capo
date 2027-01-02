"""Generated from Smithy shape ``com.amazonaws.ec2#UnassignPrivateIpAddressesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ip_prefix_list
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.private_ip_address_string_list


class UnassignPrivateIpAddressesRequest(TypedDict, closed=True):
    ipv4_prefixes: NotRequired["capo_ec2.types.ip_prefix_list.IpPrefixList"]
    """<p>The IPv4 prefixes to unassign from the network interface.</p>"""
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    private_ip_addresses: NotRequired[
        "capo_ec2.types.private_ip_address_string_list.PrivateIpAddressStringList"
    ]
    """<p>The secondary private IP addresses to unassign from the network interface. You can specify this option multiple times to unassign more than one IP address.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: UnassignPrivateIpAddressesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ipv4_prefixes" in value:
        import capo_ec2.types.ip_prefix_list

        capo_ec2.types.ip_prefix_list._serialize_ec2_query(
            value["ipv4_prefixes"], pairs, f"{key_prefix}Ipv4Prefix"
        )
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "private_ip_addresses" in value:
        import capo_ec2.types.private_ip_address_string_list

        capo_ec2.types.private_ip_address_string_list._serialize_ec2_query(
            value["private_ip_addresses"], pairs, f"{key_prefix}PrivateIpAddress"
        )
