"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetChanges``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.resource_record_set_change

ResourceRecordSetChanges: TypeAlias = list[
    "capo_route_53.types.resource_record_set_change.ResourceRecordSetChange"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ResourceRecordSetChanges:
    import capo_route_53.types.resource_record_set_change

    out: ResourceRecordSetChanges = []
    for child in el.findall("ResourceRecordSetChange"):
        out.append(
            capo_route_53.types.resource_record_set_change._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ResourceRecordSetChanges:
    import capo_route_53.types.resource_record_set_change

    out: ResourceRecordSetChanges = []
    for child in parent.findall(tag):
        out.append(
            capo_route_53.types.resource_record_set_change._deserialize_xml(child)
        )
    return out
