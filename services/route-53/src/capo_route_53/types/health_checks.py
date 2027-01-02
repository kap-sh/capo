"""Generated from Smithy shape ``com.amazonaws.route53#HealthChecks``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.health_check

HealthChecks: TypeAlias = list["capo_route_53.types.health_check.HealthCheck"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HealthChecks:
    import capo_route_53.types.health_check

    out: HealthChecks = []
    for child in el.findall("HealthCheck"):
        out.append(capo_route_53.types.health_check._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> HealthChecks:
    import capo_route_53.types.health_check

    out: HealthChecks = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.health_check._deserialize_xml(child))
    return out
