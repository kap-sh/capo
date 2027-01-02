"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetProtections``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.resource_record_set_protection

ResourceRecordSetProtections: TypeAlias = list[
    "capo_route_53.types.resource_record_set_protection.ResourceRecordSetProtection"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ResourceRecordSetProtections:
    import capo_route_53.types.resource_record_set_protection

    out: ResourceRecordSetProtections = []
    for child in el.findall("ResourceRecordSetProtection"):
        out.append(
            capo_route_53.types.resource_record_set_protection._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ResourceRecordSetProtections:
    import capo_route_53.types.resource_record_set_protection

    out: ResourceRecordSetProtections = []
    for child in parent.findall(tag):
        out.append(
            capo_route_53.types.resource_record_set_protection._deserialize_xml(child)
        )
    return out
