"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilterRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.traffic_direction
    import capo_ec2.types.traffic_mirror_port_range
    import capo_ec2.types.traffic_mirror_rule_action


class TrafficMirrorFilterRule(TypedDict, closed=True):
    traffic_mirror_filter_rule_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Traffic Mirror rule.</p>"""
    traffic_mirror_filter_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Traffic Mirror filter that the rule is associated with.</p>"""
    traffic_direction: NotRequired["capo_ec2.types.traffic_direction.TrafficDirection"]
    """<p>The traffic direction assigned to the Traffic Mirror rule.</p>"""
    rule_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The rule number of the Traffic Mirror rule.</p>"""
    rule_action: NotRequired[
        "capo_ec2.types.traffic_mirror_rule_action.TrafficMirrorRuleAction"
    ]
    """<p>The action assigned to the Traffic Mirror rule.</p>"""
    protocol: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The protocol assigned to the Traffic Mirror rule.</p>"""
    destination_port_range: NotRequired[
        "capo_ec2.types.traffic_mirror_port_range.TrafficMirrorPortRange"
    ]
    """<p>The destination port range assigned to the Traffic Mirror rule.</p>"""
    source_port_range: NotRequired[
        "capo_ec2.types.traffic_mirror_port_range.TrafficMirrorPortRange"
    ]
    """<p>The source port range assigned to the Traffic Mirror rule.</p>"""
    destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination CIDR block assigned to the Traffic Mirror rule.</p>"""
    source_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The source CIDR block assigned to the Traffic Mirror rule.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the Traffic Mirror rule.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Tags on Traffic Mirroring filter rules.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TrafficMirrorFilterRule:
    out: TrafficMirrorFilterRule = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_filter_rule_id = el.find("trafficMirrorFilterRuleId")
    if child_traffic_mirror_filter_rule_id is not None:
        out["traffic_mirror_filter_rule_id"] = str(
            child_traffic_mirror_filter_rule_id.text or ""
        )
    child_traffic_mirror_filter_id = el.find("trafficMirrorFilterId")
    if child_traffic_mirror_filter_id is not None:
        out["traffic_mirror_filter_id"] = str(child_traffic_mirror_filter_id.text or "")
    child_traffic_direction = el.find("trafficDirection")
    if child_traffic_direction is not None:
        import capo_ec2.types.traffic_direction

        out["traffic_direction"] = (
            capo_ec2.types.traffic_direction._deserialize_ec2_query(
                child_traffic_direction
            )
        )
    child_rule_number = el.find("ruleNumber")
    if child_rule_number is not None:
        out["rule_number"] = int(child_rule_number.text or "")
    child_rule_action = el.find("ruleAction")
    if child_rule_action is not None:
        import capo_ec2.types.traffic_mirror_rule_action

        out["rule_action"] = (
            capo_ec2.types.traffic_mirror_rule_action._deserialize_ec2_query(
                child_rule_action
            )
        )
    child_protocol = el.find("protocol")
    if child_protocol is not None:
        out["protocol"] = int(child_protocol.text or "")
    child_destination_port_range = el.find("destinationPortRange")
    if child_destination_port_range is not None:
        import capo_ec2.types.traffic_mirror_port_range

        out["destination_port_range"] = (
            capo_ec2.types.traffic_mirror_port_range._deserialize_ec2_query(
                child_destination_port_range
            )
        )
    child_source_port_range = el.find("sourcePortRange")
    if child_source_port_range is not None:
        import capo_ec2.types.traffic_mirror_port_range

        out["source_port_range"] = (
            capo_ec2.types.traffic_mirror_port_range._deserialize_ec2_query(
                child_source_port_range
            )
        )
    child_destination_cidr_block = el.find("destinationCidrBlock")
    if child_destination_cidr_block is not None:
        out["destination_cidr_block"] = str(child_destination_cidr_block.text or "")
    child_source_cidr_block = el.find("sourceCidrBlock")
    if child_source_cidr_block is not None:
        out["source_cidr_block"] = str(child_source_cidr_block.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
