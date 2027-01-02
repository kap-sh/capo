"""Generated from Smithy shape ``com.amazonaws.route53#GeoLocationDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.geo_location_details

GeoLocationDetailsList: TypeAlias = list[
    "capo_route_53.types.geo_location_details.GeoLocationDetails"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GeoLocationDetailsList:
    import capo_route_53.types.geo_location_details

    out: GeoLocationDetailsList = []
    for child in el.findall("GeoLocationDetails"):
        out.append(capo_route_53.types.geo_location_details._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> GeoLocationDetailsList:
    import capo_route_53.types.geo_location_details

    out: GeoLocationDetailsList = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.geo_location_details._deserialize_xml(child))
    return out
