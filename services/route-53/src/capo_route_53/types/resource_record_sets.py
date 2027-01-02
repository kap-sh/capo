"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSets``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.resource_record_set

ResourceRecordSets: TypeAlias = list[
    "capo_route_53.types.resource_record_set.ResourceRecordSet"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ResourceRecordSets:
    import capo_route_53.types.resource_record_set

    out: ResourceRecordSets = []
    for child in el.findall("ResourceRecordSet"):
        out.append(capo_route_53.types.resource_record_set._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ResourceRecordSets:
    import capo_route_53.types.resource_record_set

    out: ResourceRecordSets = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.resource_record_set._deserialize_xml(child))
    return out
