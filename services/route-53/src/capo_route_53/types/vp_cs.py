"""Generated from Smithy shape ``com.amazonaws.route53#VPCs``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.vpc

VPCs: TypeAlias = list["capo_route_53.types.vpc.VPC"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> VPCs:
    import capo_route_53.types.vpc

    out: VPCs = []
    for child in el.findall("VPC"):
        out.append(capo_route_53.types.vpc._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> VPCs:
    import capo_route_53.types.vpc

    out: VPCs = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.vpc._deserialize_xml(child))
    return out
