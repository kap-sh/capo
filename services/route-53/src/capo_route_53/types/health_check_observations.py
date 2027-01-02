"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckObservations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.health_check_observation

HealthCheckObservations: TypeAlias = list[
    "capo_route_53.types.health_check_observation.HealthCheckObservation"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HealthCheckObservations:
    import capo_route_53.types.health_check_observation

    out: HealthCheckObservations = []
    for child in el.findall("HealthCheckObservation"):
        out.append(capo_route_53.types.health_check_observation._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> HealthCheckObservations:
    import capo_route_53.types.health_check_observation

    out: HealthCheckObservations = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.health_check_observation._deserialize_xml(child))
    return out
