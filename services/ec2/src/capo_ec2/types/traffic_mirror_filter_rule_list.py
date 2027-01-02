"""Generated from Smithy shape ``com.amazonaws.ec2#TrafficMirrorFilterRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.traffic_mirror_filter_rule

TrafficMirrorFilterRuleList: TypeAlias = list[
    "capo_ec2.types.traffic_mirror_filter_rule.TrafficMirrorFilterRule"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TrafficMirrorFilterRuleList:
    import capo_ec2.types.traffic_mirror_filter_rule

    out: TrafficMirrorFilterRuleList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.traffic_mirror_filter_rule._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> TrafficMirrorFilterRuleList:
    import capo_ec2.types.traffic_mirror_filter_rule

    out: TrafficMirrorFilterRuleList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.traffic_mirror_filter_rule._deserialize_ec2_query(child)
        )
    return out
