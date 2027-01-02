"""Generated from Smithy shape ``com.amazonaws.s3#EncryptionTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.encryption_type

EncryptionTypeList: TypeAlias = list["capo_s3.types.encryption_type.EncryptionType"]


# --- restXml ser/de ---
def _serialize_xml(value: EncryptionTypeList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3.types.encryption_type

        capo_s3.types.encryption_type._serialize_xml(item, el, "EncryptionType")


def _deserialize_xml(el: Element) -> EncryptionTypeList:
    import capo_s3.types.encryption_type

    out: EncryptionTypeList = []
    for child in el.findall("EncryptionType"):
        out.append(capo_s3.types.encryption_type._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: EncryptionTypeList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3.types.encryption_type

        capo_s3.types.encryption_type._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> EncryptionTypeList:
    import capo_s3.types.encryption_type

    out: EncryptionTypeList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.encryption_type._deserialize_xml(child))
    return out
