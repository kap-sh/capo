"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.domain_item

DomainList: TypeAlias = list["capo_cloudfront.types.domain_item.DomainItem"]


# --- restXml ser/de ---
def _serialize_xml(value: DomainList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_cloudfront.types.domain_item

        capo_cloudfront.types.domain_item._serialize_xml(item, el, "member")


def _serialize_xml_flat(value: DomainList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_cloudfront.types.domain_item

        capo_cloudfront.types.domain_item._serialize_xml(item, parent, tag)
