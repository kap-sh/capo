"""Generated from Smithy shape ``com.amazonaws.route53#HostedZones``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.hosted_zone

HostedZones: TypeAlias = list["capo_route_53.types.hosted_zone.HostedZone"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HostedZones:
    import capo_route_53.types.hosted_zone

    out: HostedZones = []
    for child in el.findall("HostedZone"):
        out.append(capo_route_53.types.hosted_zone._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> HostedZones:
    import capo_route_53.types.hosted_zone

    out: HostedZones = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.hosted_zone._deserialize_xml(child))
    return out
