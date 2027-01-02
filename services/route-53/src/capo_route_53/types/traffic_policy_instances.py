"""Generated from Smithy shape ``com.amazonaws.route53#TrafficPolicyInstances``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.traffic_policy_instance

TrafficPolicyInstances: TypeAlias = list[
    "capo_route_53.types.traffic_policy_instance.TrafficPolicyInstance"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> TrafficPolicyInstances:
    import capo_route_53.types.traffic_policy_instance

    out: TrafficPolicyInstances = []
    for child in el.findall("TrafficPolicyInstance"):
        out.append(capo_route_53.types.traffic_policy_instance._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> TrafficPolicyInstances:
    import capo_route_53.types.traffic_policy_instance

    out: TrafficPolicyInstances = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.traffic_policy_instance._deserialize_xml(child))
    return out
