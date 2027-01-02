"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.prefix_list_resource_id
    import capo_ec2.types.security_group_id
    import capo_ec2.types.string


class SecurityGroupRuleRequest(TypedDict, closed=True):
    ip_protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>The IP protocol name (<code>tcp</code>, <code>udp</code>, <code>icmp</code>, <code>icmpv6</code>) or number (see <a href="http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml">Protocol Numbers</a>). </p> <p>Use <code>-1</code> to specify all protocols.</p>"""
    from_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP type or -1 (all ICMP types).</p>"""
    to_port: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes).</p>"""
    cidr_ipv4: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR range. To specify a single IPv4 address, use the /32 prefix length. </p>"""
    cidr_ipv6: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR range. To specify a single IPv6 address, use the /128 prefix length.</p>"""
    prefix_list_id: NotRequired[
        "capo_ec2.types.prefix_list_resource_id.PrefixListResourceId"
    ]
    """<p>The ID of the prefix list.</p>"""
    referenced_group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group that is referenced in the security group rule.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the security group rule.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecurityGroupRuleRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ip_protocol" in value:
        pairs.append((f"{key_prefix}IpProtocol", str(value["ip_protocol"])))
    if "from_port" in value:
        pairs.append((f"{key_prefix}FromPort", str(value["from_port"])))
    if "to_port" in value:
        pairs.append((f"{key_prefix}ToPort", str(value["to_port"])))
    if "cidr_ipv4" in value:
        pairs.append((f"{key_prefix}CidrIpv4", str(value["cidr_ipv4"])))
    if "cidr_ipv6" in value:
        pairs.append((f"{key_prefix}CidrIpv6", str(value["cidr_ipv6"])))
    if "prefix_list_id" in value:
        pairs.append((f"{key_prefix}PrefixListId", str(value["prefix_list_id"])))
    if "referenced_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReferencedGroupId", str(value["referenced_group_id"]))
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
