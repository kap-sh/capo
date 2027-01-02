"""Generated from Smithy shape ``com.amazonaws.s3#Grants``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.grant

Grants: TypeAlias = list["capo_s3.types.grant.Grant"]


# --- restXml ser/de ---
def _serialize_xml(value: Grants, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3.types.grant

        capo_s3.types.grant._serialize_xml(item, el, "Grant")


def _deserialize_xml(el: Element) -> Grants:
    import capo_s3.types.grant

    out: Grants = []
    for child in el.findall("Grant"):
        out.append(capo_s3.types.grant._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: Grants, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3.types.grant

        capo_s3.types.grant._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> Grants:
    import capo_s3.types.grant

    out: Grants = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.grant._deserialize_xml(child))
    return out
