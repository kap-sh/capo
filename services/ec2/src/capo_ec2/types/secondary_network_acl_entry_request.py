"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
    value: SecondaryNetworkAclEntryRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "action" in value:
        import capo_ec2.types.secondary_network_acl_entry_action

        capo_ec2.types.secondary_network_acl_entry_action.serialize_ec2_query(
            value["action"], pairs, f"{key_prefix}Action"
        )
    if "direction" in value:
        import capo_ec2.types.secondary_network_acl_entry_direction

        capo_ec2.types.secondary_network_acl_entry_direction.serialize_ec2_query(
            value["direction"], pairs, f"{key_prefix}Direction"
        )
    if "icmp_type_code" in value:
        import capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request

        capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request.serialize_ec2_query(
            value["icmp_type_code"], pairs, f"{key_prefix}IcmpTypeCode"
        )
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))
    if "port_range" in value:
        import capo_ec2.types.secondary_network_acl_entry_port_range_request

        capo_ec2.types.secondary_network_acl_entry_port_range_request.serialize_ec2_query(
            value["port_range"], pairs, f"{key_prefix}PortRange"
        )
    if "protocol" in value:
        pairs.append((f"{key_prefix}Protocol", str(value["protocol"])))
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntryRequest:
    out: SecondaryNetworkAclEntryRequest = {}  # type: ignore[typeddict-item]
    child_action = el.find("Action")
    if child_action is not None:
        import capo_ec2.types.secondary_network_acl_entry_action

        out["action"] = (
            capo_ec2.types.secondary_network_acl_entry_action.deserialize_ec2_query(
                child_action
            )
        )
    child_direction = el.find("Direction")
    if child_direction is not None:
        import capo_ec2.types.secondary_network_acl_entry_direction

        out["direction"] = (
            capo_ec2.types.secondary_network_acl_entry_direction.deserialize_ec2_query(
                child_direction
            )
        )
    child_icmp_type_code = el.find("IcmpTypeCode")
    if child_icmp_type_code is not None:
        import capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request

        out["icmp_type_code"] = (
            capo_ec2.types.secondary_network_acl_entry_icmp_type_code_request.deserialize_ec2_query(
                child_icmp_type_code
            )
        )
    child_ipv4_cidr_block = el.find("Ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_ipv6_cidr_block = el.find("Ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    child_port_range = el.find("PortRange")
    if child_port_range is not None:
        import capo_ec2.types.secondary_network_acl_entry_port_range_request

        out["port_range"] = (
            capo_ec2.types.secondary_network_acl_entry_port_range_request.deserialize_ec2_query(
                child_port_range
            )
        )
    child_protocol = el.find("Protocol")
    if child_protocol is not None:
        out["protocol"] = int(child_protocol.text or "")
    child_rule_number = el.find("RuleNumber")
    if child_rule_number is not None:
        out["rule_number"] = int(child_rule_number.text or "")
    return out
