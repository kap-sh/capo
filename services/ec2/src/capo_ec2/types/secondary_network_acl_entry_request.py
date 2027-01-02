"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.secondary_network_acl_entry_action
    import capo_ec2.types.secondary_network_acl_entry_direction
    import capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request
    import capo_ec2.types.secondary_network_acl_entry_port_range_request
    import capo_ec2.types.string


class SecondaryNetworkAclEntryRequest(TypedDict, closed=True):
    action: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_action.SecondaryNetworkAclEntryAction"
    ]
    """<p>The action to take on traffic that matches the entry.</p>"""
    direction: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_direction.SecondaryNetworkAclEntryDirection"
    ]
    """<p>The direction of traffic that the entry applies to.</p>"""
    icmp_type_code: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request.SecondaryNetworkAclEntryIcmpTypeCodeRequest"
    ]
    """<p>The ICMP type and code that the entry applies to. An ICMP type and code is required for ICMP (protocol 1) and ICMPv6 (protocol 58), and isn't accepted for any other protocol.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block that the entry matches. You must specify either <code>Ipv4CidrBlock</code> or <code>Ipv6CidrBlock</code>, but not both, and it must match the address family of the secondary network ACL.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block that the entry matches. You must specify either <code>Ipv4CidrBlock</code> or <code>Ipv6CidrBlock</code>, but not both, and it must match the address family of the secondary network ACL.</p>"""
    port_range: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_port_range_request.SecondaryNetworkAclEntryPortRangeRequest"
    ]
    """<p>The range of ports that the entry applies to. A port range is required for TCP (protocol 6) and UDP (protocol 17), and isn't accepted for any other protocol.</p>"""
    protocol: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The protocol number that the entry applies to. Specify <code>-1</code> for all protocols, or a protocol number from 0 to 255.</p>"""
    rule_number: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number.</p> <p>Constraints: Positive integer from 1 to 32766.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkAclEntryRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "action" in value:
        import capo_ec2.types.secondary_network_acl_entry_action

        capo_ec2.types.secondary_network_acl_entry_action._serialize_ec2_query(
            value["action"], pairs, f"{key_prefix}Action"
        )
    if "direction" in value:
        import capo_ec2.types.secondary_network_acl_entry_direction

        capo_ec2.types.secondary_network_acl_entry_direction._serialize_ec2_query(
            value["direction"], pairs, f"{key_prefix}Direction"
        )
    if "icmp_type_code" in value:
        import capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request

        capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request._serialize_ec2_query(
            value["icmp_type_code"], pairs, f"{key_prefix}IcmpTypeCode"
        )
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))
    if "port_range" in value:
        import capo_ec2.types.secondary_network_acl_entry_port_range_request

        capo_ec2.types.secondary_network_acl_entry_port_range_request._serialize_ec2_query(
            value["port_range"], pairs, f"{key_prefix}PortRange"
        )
    if "protocol" in value:
        pairs.append((f"{key_prefix}Protocol", str(value["protocol"])))
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))
