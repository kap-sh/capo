"""Generated from Smithy shape ``com.amazonaws.s3#ObjectIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.object_identifier

ObjectIdentifierList: TypeAlias = list[
    "capo_s3.types.object_identifier.ObjectIdentifier"
]


# --- restXml ser/de ---
def _serialize_xml(value: ObjectIdentifierList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3.types.object_identifier

        capo_s3.types.object_identifier._serialize_xml(item, el, "member")


def _serialize_xml_flat(value: ObjectIdentifierList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3.types.object_identifier

        capo_s3.types.object_identifier._serialize_xml(item, parent, tag)
