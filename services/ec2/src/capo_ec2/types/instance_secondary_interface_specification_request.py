"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceSecondaryInterfaceSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_secondary_interface_ipv6_address_list_request
    import capo_ec2.types.instance_secondary_interface_private_ip_address_list_request
    import capo_ec2.types.integer
    import capo_ec2.types.secondary_interface_type
    import capo_ec2.types.secondary_interface_vlan_mode
    import capo_ec2.types.secondary_subnet_id


class InstanceSecondaryInterfaceSpecificationRequest(TypedDict, closed=True):
    delete_on_termination: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the secondary interface is deleted when the instance is terminated.</p> <p>The only supported value for this field is <code>true</code>.</p>"""
    device_index: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The device index for the secondary interface attachment.</p>"""
    private_ip_addresses: NotRequired[
        "capo_ec2.types.instance_secondary_interface_private_ip_address_list_request.InstanceSecondaryInterfacePrivateIpAddressListRequest"
    ]
    """<p>The private IPv4 addresses to assign to the secondary interface.</p>"""
    private_ip_address_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of private IPv4 addresses to assign to the secondary interface.</p>"""
    ipv6_addresses: NotRequired[
        "capo_ec2.types.instance_secondary_interface_ipv6_address_list_request.InstanceSecondaryInterfaceIpv6AddressListRequest"
    ]
    """<p>The IPv6 addresses to assign to the secondary interface. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both <code>Ipv6Addresses</code> and <code>Ipv6AddressCount</code>. Supported only for <code>virtual-edge</code> secondary networks.</p>"""
    ipv6_address_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of IPv6 addresses to assign to the secondary interface. The value must be greater than 0. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both <code>Ipv6Addresses</code> and <code>Ipv6AddressCount</code>. Supported only for <code>virtual-edge</code> secondary networks.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    interface_type: NotRequired[
        "capo_ec2.types.secondary_interface_type.SecondaryInterfaceType"
    ]
    """<p>The type of secondary interface.</p>"""
    network_card_index: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The index of the network card. The network card must support secondary interfaces.</p>"""
    ena_queue_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of ENA queues to create for the secondary interface. The value must be a power of 2 and can't exceed the maximum for each interface. The total for the interfaces on a network card can't exceed the network card's maximum. If you don't specify a value, Amazon EC2 uses the network card's default. Supported only for <code>virtual-edge</code> secondary networks.</p>"""
    vlan_mode: NotRequired[
        "capo_ec2.types.secondary_interface_vlan_mode.SecondaryInterfaceVlanMode"
    ]
    """<p>The VLAN mode of the secondary interface. Required for secondary interfaces in <code>virtual-edge</code> secondary networks, and not supported for secondary interfaces in <code>rdma</code> secondary networks.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceSecondaryInterfaceSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "delete_on_termination" in value:
        pairs.append(
            (
                f"{key_prefix}DeleteOnTermination",
                "true" if value["delete_on_termination"] else "false",
            )
        )
    if "device_index" in value:
        pairs.append((f"{key_prefix}DeviceIndex", str(value["device_index"])))
    if "private_ip_addresses" in value:
        import capo_ec2.types.instance_secondary_interface_private_ip_address_list_request

        capo_ec2.types.instance_secondary_interface_private_ip_address_list_request._serialize_ec2_query(
            value["private_ip_addresses"], pairs, f"{key_prefix}PrivateIpAddress"
        )
    if "private_ip_address_count" in value:
        pairs.append(
            (
                f"{key_prefix}PrivateIpAddressCount",
                str(value["private_ip_address_count"]),
            )
        )
    if "ipv6_addresses" in value:
        import capo_ec2.types.instance_secondary_interface_ipv6_address_list_request

        capo_ec2.types.instance_secondary_interface_ipv6_address_list_request._serialize_ec2_query(
            value["ipv6_addresses"], pairs, f"{key_prefix}Ipv6Address"
        )
    if "ipv6_address_count" in value:
        pairs.append(
            (f"{key_prefix}Ipv6AddressCount", str(value["ipv6_address_count"]))
        )
    if "secondary_subnet_id" in value:
        pairs.append(
            (f"{key_prefix}SecondarySubnetId", str(value["secondary_subnet_id"]))
        )
    if "interface_type" in value:
        import capo_ec2.types.secondary_interface_type

        capo_ec2.types.secondary_interface_type._serialize_ec2_query(
            value["interface_type"], pairs, f"{key_prefix}InterfaceType"
        )
    if "network_card_index" in value:
        pairs.append(
            (f"{key_prefix}NetworkCardIndex", str(value["network_card_index"]))
        )
    if "ena_queue_count" in value:
        pairs.append((f"{key_prefix}EnaQueueCount", str(value["ena_queue_count"])))
    if "vlan_mode" in value:
        import capo_ec2.types.secondary_interface_vlan_mode

        capo_ec2.types.secondary_interface_vlan_mode._serialize_ec2_query(
            value["vlan_mode"], pairs, f"{key_prefix}VlanMode"
        )
