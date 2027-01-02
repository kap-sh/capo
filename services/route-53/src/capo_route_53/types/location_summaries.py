"""Generated from Smithy shape ``com.amazonaws.route53#LocationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.location_summary

LocationSummaries: TypeAlias = list[
    "capo_route_53.types.location_summary.LocationSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> LocationSummaries:
    import capo_route_53.types.location_summary

    out: LocationSummaries = []
    for child in el.findall("member"):
        out.append(capo_route_53.types.location_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> LocationSummaries:
    import capo_route_53.types.location_summary

    out: LocationSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.location_summary._deserialize_xml(child))
    return out
