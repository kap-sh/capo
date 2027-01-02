"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisSecurityGroupRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.port_range
    import capo_ec2.types.string


class AnalysisSecurityGroupRule(TypedDict, closed=True):
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address range, in CIDR notation.</p>"""
    direction: NotRequired["capo_ec2.types.string.String"]
    """<p>The direction. The following are the possible values:</p> <ul> <li> <p>egress</p> </li> <li> <p>ingress</p> </li> </ul>"""
    security_group_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The security group ID.</p>"""
    port_range: NotRequired["capo_ec2.types.port_range.PortRange"]
    """<p>The port range.</p>"""
    prefix_list_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The prefix list ID.</p>"""
    protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>The protocol name.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AnalysisSecurityGroupRule:
    out: AnalysisSecurityGroupRule = {}  # type: ignore[typeddict-item]
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_direction = el.find("direction")
    if child_direction is not None:
        out["direction"] = str(child_direction.text or "")
    child_security_group_id = el.find("securityGroupId")
    if child_security_group_id is not None:
        out["security_group_id"] = str(child_security_group_id.text or "")
    child_port_range = el.find("portRange")
    if child_port_range is not None:
        import capo_ec2.types.port_range

        out["port_range"] = capo_ec2.types.port_range._deserialize_ec2_query(
            child_port_range
        )
    child_prefix_list_id = el.find("prefixListId")
    if child_prefix_list_id is not None:
        out["prefix_list_id"] = str(child_prefix_list_id.text or "")
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        out["protocol"] = str(child_protocol.text or "")
    return out
