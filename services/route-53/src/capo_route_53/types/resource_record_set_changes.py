"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetChanges``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_record_set_change

ResourceRecordSetChanges: TypeAlias = list[
    "capo_route_53.types.resource_record_set_change.ResourceRecordSetChange"
]


# --- restXml ser/de ---
def serialize_xml(value: ResourceRecordSetChanges, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_route_53.types.resource_record_set_change

        capo_route_53.types.resource_record_set_change.serialize_xml(
            item, el, "ResourceRecordSetChange"
        )


def deserialize_xml(el: Element) -> ResourceRecordSetChanges:
    import capo_route_53.types.resource_record_set_change

    out: ResourceRecordSetChanges = []
    for child in el.findall("ResourceRecordSetChange"):
        out.append(
            capo_route_53.types.resource_record_set_change.deserialize_xml(child)
        )
    return out


def serialize_xml_flat(
    value: ResourceRecordSetChanges, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_route_53.types.resource_record_set_change

        capo_route_53.types.resource_record_set_change.serialize_xml(item, parent, tag)


def deserialize_xml_flat(parent: Element, tag: str) -> ResourceRecordSetChanges:
    import capo_route_53.types.resource_record_set_change

    out: ResourceRecordSetChanges = []
    for child in parent.findall(tag):
        out.append(
            capo_route_53.types.resource_record_set_change.deserialize_xml(child)
        )
    return out
