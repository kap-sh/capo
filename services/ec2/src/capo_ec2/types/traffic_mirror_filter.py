"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.traffic_mirror_filter_rule_list
    import capo_ec2.types.traffic_mirror_network_service_list


class TrafficMirrorFilter(TypedDict, closed=True):
    traffic_mirror_filter_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Traffic Mirror filter.</p>"""
    ingress_filter_rules: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_rule_list.TrafficMirrorFilterRuleList"
    ]
    """<p>Information about the ingress rules that are associated with the Traffic Mirror filter.</p>"""
    egress_filter_rules: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_rule_list.TrafficMirrorFilterRuleList"
    ]
    """<p>Information about the egress rules that are associated with the Traffic Mirror filter.</p>"""
    network_services: NotRequired[
        "capo_ec2.types.traffic_mirror_network_service_list.TrafficMirrorNetworkServiceList"
    ]
    """<p>The network service traffic that is associated with the Traffic Mirror filter.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the Traffic Mirror filter.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the Traffic Mirror filter.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TrafficMirrorFilter:
    out: TrafficMirrorFilter = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_filter_id = el.find("trafficMirrorFilterId")
    if child_traffic_mirror_filter_id is not None:
        out["traffic_mirror_filter_id"] = str(child_traffic_mirror_filter_id.text or "")
    child_ingress_filter_rules = el.find("ingressFilterRuleSet")
    if child_ingress_filter_rules is not None:
        import capo_ec2.types.traffic_mirror_filter_rule_list

        out["ingress_filter_rules"] = (
            capo_ec2.types.traffic_mirror_filter_rule_list._deserialize_ec2_query(
                child_ingress_filter_rules
            )
        )
    child_egress_filter_rules = el.find("egressFilterRuleSet")
    if child_egress_filter_rules is not None:
        import capo_ec2.types.traffic_mirror_filter_rule_list

        out["egress_filter_rules"] = (
            capo_ec2.types.traffic_mirror_filter_rule_list._deserialize_ec2_query(
                child_egress_filter_rules
            )
        )
    child_network_services = el.find("networkServiceSet")
    if child_network_services is not None:
        import capo_ec2.types.traffic_mirror_network_service_list

        out["network_services"] = (
            capo_ec2.types.traffic_mirror_network_service_list._deserialize_ec2_query(
                child_network_services
            )
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
