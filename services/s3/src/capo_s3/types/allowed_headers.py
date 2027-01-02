"""Generated from Smithy shape ``com.amazonaws.s3#AllowedHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.allowed_header

AllowedHeaders: TypeAlias = list["capo_s3.types.allowed_header.AllowedHeader"]


# --- restXml ser/de ---
def _serialize_xml(value: AllowedHeaders, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        SubElement(el, "member").text = str(item)


def _deserialize_xml(el: Element) -> AllowedHeaders:
    out: AllowedHeaders = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_xml_flat(value: AllowedHeaders, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        SubElement(parent, tag).text = str(item)


def _deserialize_xml_flat(parent: Element, tag: str) -> AllowedHeaders:
    out: AllowedHeaders = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
