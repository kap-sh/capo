"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkAclEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.secondary_network_acl_entry_action
    import capo_ec2.types.secondary_network_acl_entry_direction
    import capo_ec2.types.secondary_network_acl_entry_icmp_type_code
    import capo_ec2.types.secondary_network_acl_entry_port_range
    import capo_ec2.types.secondary_network_acl_id
    import capo_ec2.types.string


class SecondaryNetworkAclEntry(TypedDict, closed=True):
    secondary_network_acl_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_id.SecondaryNetworkAclId"
    ]
    """<p>The ID of the secondary network ACL.</p>"""
    rule_number: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number.</p>"""
    protocol: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The protocol number that the entry applies to.</p>"""
    port_range: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_port_range.SecondaryNetworkAclEntryPortRange"
    ]
    """<p>The range of ports that the entry applies to. For a protocol other than TCP (protocol 6) or UDP (protocol 17), <code>from</code> and <code>to</code> are both <code>-1</code>.</p>"""
    icmp_type_code: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_icmp_type_code.SecondaryNetworkAclEntryIcmpTypeCode"
    ]
    """<p>The ICMP type and code that the entry applies to. Returned only for entries that specify the ICMP (protocol 1) or ICMPv6 (protocol 58) protocol.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block that the entry matches.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block that the entry matches.</p>"""
    direction: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_direction.SecondaryNetworkAclEntryDirection"
    ]
    """<p>The direction of traffic that the entry applies to.</p>"""
    action: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_action.SecondaryNetworkAclEntryAction"
    ]
    """<p>The action to take on traffic that matches the entry.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the secondary network ACL.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondaryNetworkAclEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acl_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclId",
                str(value["secondary_network_acl_id"]),
            )
        )
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))
    if "protocol" in value:
        pairs.append((f"{key_prefix}Protocol", str(value["protocol"])))
    if "port_range" in value:
        import capo_ec2.types.secondary_network_acl_entry_port_range

        capo_ec2.types.secondary_network_acl_entry_port_range.serialize_ec2_query(
            value["port_range"], pairs, f"{key_prefix}PortRange"
        )
    if "icmp_type_code" in value:
        import capo_ec2.types.secondary_network_acl_entry_icmp_type_code

        capo_ec2.types.secondary_network_acl_entry_icmp_type_code.serialize_ec2_query(
            value["icmp_type_code"], pairs, f"{key_prefix}IcmpTypeCode"
        )
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))
    if "direction" in value:
        import capo_ec2.types.secondary_network_acl_entry_direction

        capo_ec2.types.secondary_network_acl_entry_direction.serialize_ec2_query(
            value["direction"], pairs, f"{key_prefix}Direction"
        )
    if "action" in value:
        import capo_ec2.types.secondary_network_acl_entry_action

        capo_ec2.types.secondary_network_acl_entry_action.serialize_ec2_query(
            value["action"], pairs, f"{key_prefix}Action"
        )
    if "owner_id" in value:
        pairs.append((f"{key_prefix}OwnerId", str(value["owner_id"])))


def deserialize_ec2_query(el: Element) -> SecondaryNetworkAclEntry:
    out: SecondaryNetworkAclEntry = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_id = el.find("secondaryNetworkAclId")
    if child_secondary_network_acl_id is not None:
        out["secondary_network_acl_id"] = str(child_secondary_network_acl_id.text or "")
    child_rule_number = el.find("ruleNumber")
    if child_rule_number is not None:
        out["rule_number"] = int(child_rule_number.text or "")
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        out["protocol"] = int(child_protocol.text or "")
    child_port_range = el.find("portRange")
    if child_port_range is not None:
        import capo_ec2.types.secondary_network_acl_entry_port_range

        out["port_range"] = (
            capo_ec2.types.secondary_network_acl_entry_port_range.deserialize_ec2_query(
                child_port_range
            )
        )
    child_icmp_type_code = el.find("icmpTypeCode")
    if child_icmp_type_code is not None:
        import capo_ec2.types.secondary_network_acl_entry_icmp_type_code

        out["icmp_type_code"] = (
            capo_ec2.types.secondary_network_acl_entry_icmp_type_code.deserialize_ec2_query(
                child_icmp_type_code
            )
        )
    child_ipv4_cidr_block = el.find("ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_ipv6_cidr_block = el.find("ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    child_direction = el.find("direction")
    if child_direction is not None:
        import capo_ec2.types.secondary_network_acl_entry_direction

        out["direction"] = (
            capo_ec2.types.secondary_network_acl_entry_direction.deserialize_ec2_query(
                child_direction
            )
        )
    child_action = el.find("action")
    if child_action is not None:
        import capo_ec2.types.secondary_network_acl_entry_action

        out["action"] = (
            capo_ec2.types.secondary_network_acl_entry_action.deserialize_ec2_query(
                child_action
            )
        )
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
