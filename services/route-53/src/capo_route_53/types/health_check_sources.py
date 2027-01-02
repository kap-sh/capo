"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSources``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source

HealthCheckSources: TypeAlias = list[
    "capo_route_53.types.health_check_source.HealthCheckSource"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HealthCheckSources:
    import capo_route_53.types.health_check_source

    out: HealthCheckSources = []
    for child in el.findall("HealthCheckSource"):
        out.append(capo_route_53.types.health_check_source._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> HealthCheckSources:
    import capo_route_53.types.health_check_source

    out: HealthCheckSources = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.health_check_source._deserialize_xml(child))
    return out
