"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTrafficMirrorFilterRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.string
    import capo_ec2.types.traffic_direction
    import capo_ec2.types.traffic_mirror_filter_rule_field_list
    import capo_ec2.types.traffic_mirror_filter_rule_id_with_resolver
    import capo_ec2.types.traffic_mirror_port_range_request
    import capo_ec2.types.traffic_mirror_rule_action


class ModifyTrafficMirrorFilterRuleRequest(TypedDict, closed=True):
    traffic_mirror_filter_rule_id: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_rule_id_with_resolver.TrafficMirrorFilterRuleIdWithResolver"
    ]
    """<p>The ID of the Traffic Mirror rule.</p>"""
    traffic_direction: NotRequired["capo_ec2.types.traffic_direction.TrafficDirection"]
    """<p>The type of traffic to assign to the rule.</p>"""
    rule_number: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of the Traffic Mirror rule. This number must be unique for each Traffic Mirror rule in a given direction. The rules are processed in ascending order by rule number.</p>"""
    rule_action: NotRequired[
        "capo_ec2.types.traffic_mirror_rule_action.TrafficMirrorRuleAction"
    ]
    """<p>The action to assign to the rule.</p>"""
    destination_port_range: NotRequired[
        "capo_ec2.types.traffic_mirror_port_range_request.TrafficMirrorPortRangeRequest"
    ]
    """<p>The destination ports that are associated with the Traffic Mirror rule.</p>"""
    source_port_range: NotRequired[
        "capo_ec2.types.traffic_mirror_port_range_request.TrafficMirrorPortRangeRequest"
    ]
    """<p>The port range to assign to the Traffic Mirror rule.</p>"""
    protocol: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The protocol, for example TCP, to assign to the Traffic Mirror rule.</p>"""
    destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The destination CIDR block to assign to the Traffic Mirror rule.</p>"""
    source_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The source CIDR block to assign to the Traffic Mirror rule.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description to assign to the Traffic Mirror rule.</p>"""
    remove_fields: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_rule_field_list.TrafficMirrorFilterRuleFieldList"
    ]
    """<p>The properties that you want to remove from the Traffic Mirror filter rule.</p> <p>When you remove a property from a Traffic Mirror filter rule, the property is set to the default.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyTrafficMirrorFilterRuleRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "traffic_mirror_filter_rule_id" in value:
        pairs.append(
            (
                f"{key_prefix}TrafficMirrorFilterRuleId",
                str(value["traffic_mirror_filter_rule_id"]),
            )
        )
    if "traffic_direction" in value:
        import capo_ec2.types.traffic_direction

        capo_ec2.types.traffic_direction._serialize_ec2_query(
            value["traffic_direction"], pairs, f"{key_prefix}TrafficDirection"
        )
    if "rule_number" in value:
        pairs.append((f"{key_prefix}RuleNumber", str(value["rule_number"])))
    if "rule_action" in value:
        import capo_ec2.types.traffic_mirror_rule_action

        capo_ec2.types.traffic_mirror_rule_action._serialize_ec2_query(
            value["rule_action"], pairs, f"{key_prefix}RuleAction"
        )
    if "destination_port_range" in value:
        import capo_ec2.types.traffic_mirror_port_range_request

        capo_ec2.types.traffic_mirror_port_range_request._serialize_ec2_query(
            value["destination_port_range"], pairs, f"{key_prefix}DestinationPortRange"
        )
    if "source_port_range" in value:
        import capo_ec2.types.traffic_mirror_port_range_request

        capo_ec2.types.traffic_mirror_port_range_request._serialize_ec2_query(
            value["source_port_range"], pairs, f"{key_prefix}SourcePortRange"
        )
    if "protocol" in value:
        pairs.append((f"{key_prefix}Protocol", str(value["protocol"])))
    if "destination_cidr_block" in value:
        pairs.append(
            (f"{key_prefix}DestinationCidrBlock", str(value["destination_cidr_block"]))
        )
    if "source_cidr_block" in value:
        pairs.append((f"{key_prefix}SourceCidrBlock", str(value["source_cidr_block"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "remove_fields" in value:
        import capo_ec2.types.traffic_mirror_filter_rule_field_list

        capo_ec2.types.traffic_mirror_filter_rule_field_list._serialize_ec2_query(
            value["remove_fields"], pairs, f"{key_prefix}RemoveField"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
