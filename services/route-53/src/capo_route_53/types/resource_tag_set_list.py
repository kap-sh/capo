"""Generated from Smithy shape ``com.amazonaws.route53#ResourceTagSetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.resource_tag_set

ResourceTagSetList: TypeAlias = list[
    "capo_route_53.types.resource_tag_set.ResourceTagSet"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ResourceTagSetList:
    import capo_route_53.types.resource_tag_set

    out: ResourceTagSetList = []
    for child in el.findall("ResourceTagSet"):
        out.append(capo_route_53.types.resource_tag_set._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ResourceTagSetList:
    import capo_route_53.types.resource_tag_set

    out: ResourceTagSetList = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.resource_tag_set._deserialize_xml(child))
    return out
