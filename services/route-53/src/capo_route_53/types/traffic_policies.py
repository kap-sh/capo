"""Generated from Smithy shape ``com.amazonaws.route53#TrafficPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.traffic_policy

TrafficPolicies: TypeAlias = list["capo_route_53.types.traffic_policy.TrafficPolicy"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TrafficPolicies:
    import capo_route_53.types.traffic_policy

    out: TrafficPolicies = []
    for child in el.findall("TrafficPolicy"):
        out.append(capo_route_53.types.traffic_policy._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> TrafficPolicies:
    import capo_route_53.types.traffic_policy

    out: TrafficPolicies = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.traffic_policy._deserialize_xml(child))
    return out
