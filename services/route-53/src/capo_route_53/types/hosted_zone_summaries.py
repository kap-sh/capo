"""Generated from Smithy shape ``com.amazonaws.route53#HostedZoneSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.hosted_zone_summary

HostedZoneSummaries: TypeAlias = list[
    "capo_route_53.types.hosted_zone_summary.HostedZoneSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HostedZoneSummaries:
    import capo_route_53.types.hosted_zone_summary

    out: HostedZoneSummaries = []
    for child in el.findall("HostedZoneSummary"):
        out.append(capo_route_53.types.hosted_zone_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> HostedZoneSummaries:
    import capo_route_53.types.hosted_zone_summary

    out: HostedZoneSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.hosted_zone_summary._deserialize_xml(child))
    return out
