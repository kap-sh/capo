"""Generated from Smithy shape ``com.amazonaws.route53#DimensionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.dimension

DimensionList: TypeAlias = list["capo_route_53.types.dimension.Dimension"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DimensionList:
    import capo_route_53.types.dimension

    out: DimensionList = []
    for child in el.findall("Dimension"):
        out.append(capo_route_53.types.dimension._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DimensionList:
    import capo_route_53.types.dimension

    out: DimensionList = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.dimension._deserialize_xml(child))
    return out
