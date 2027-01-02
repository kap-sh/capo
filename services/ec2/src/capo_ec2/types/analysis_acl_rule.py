"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisAclRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.port_range
    import capo_ec2.types.string


class AnalysisAclRule(TypedDict, closed=True):
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address range, in CIDR notation.</p>"""
    egress: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the rule is an outbound rule.</p>"""
    port_range: NotRequired["capo_ec2.types.port_range.PortRange"]
    """<p>The range of ports.</p>"""
    protocol: NotRequired["capo_ec2.types.string.String"]
    """<p>The protocol.</p>"""
    rule_action: NotRequired["capo_ec2.types.string.String"]
    """<p>Indicates whether to allow or deny traffic that matches the rule.</p>"""
    rule_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The rule number.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AnalysisAclRule:
    out: AnalysisAclRule = {}  # type: ignore[typeddict-item]
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_egress = el.find("egress")
    if child_egress is not None:
        out["egress"] = (child_egress.text or "").lower() == "true"
    child_port_range = el.find("portRange")
    if child_port_range is not None:
        import capo_ec2.types.port_range

        out["port_range"] = capo_ec2.types.port_range._deserialize_ec2_query(
            child_port_range
        )
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        out["protocol"] = str(child_protocol.text or "")
    child_rule_action = el.find("ruleAction")
    if child_rule_action is not None:
        out["rule_action"] = str(child_rule_action.text or "")
    child_rule_number = el.find("ruleNumber")
    if child_rule_number is not None:
        out["rule_number"] = int(child_rule_number.text or "")
    return out
