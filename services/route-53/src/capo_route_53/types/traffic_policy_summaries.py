"""Generated from Smithy shape ``com.amazonaws.route53#TrafficPolicySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.traffic_policy_summary

TrafficPolicySummaries: TypeAlias = list[
    "capo_route_53.types.traffic_policy_summary.TrafficPolicySummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TrafficPolicySummaries:
    import capo_route_53.types.traffic_policy_summary

    out: TrafficPolicySummaries = []
    for child in el.findall("TrafficPolicySummary"):
        out.append(capo_route_53.types.traffic_policy_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> TrafficPolicySummaries:
    import capo_route_53.types.traffic_policy_summary

    out: TrafficPolicySummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.traffic_policy_summary._deserialize_xml(child))
    return out
