"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetProtectionConfigBatch``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_record_set_protection_config

ResourceRecordSetProtectionConfigBatch: TypeAlias = list[
    "capo_route_53.types.resource_record_set_protection_config.ResourceRecordSetProtectionConfig"
]


# --- restXml ser/de ---
def _serialize_xml(
    value: ResourceRecordSetProtectionConfigBatch, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_route_53.types.resource_record_set_protection_config

        capo_route_53.types.resource_record_set_protection_config._serialize_xml(
            item, el, "ResourceRecordSetProtectionConfig"
        )


def _serialize_xml_flat(
    value: ResourceRecordSetProtectionConfigBatch, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_route_53.types.resource_record_set_protection_config

        capo_route_53.types.resource_record_set_protection_config._serialize_xml(
            item, parent, tag
        )
