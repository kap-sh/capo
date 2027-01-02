"""Generated from Smithy shape ``com.amazonaws.cloudfront#AccessControlExposeHeadersList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string

AccessControlExposeHeadersList: TypeAlias = list["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _serialize_xml(
    value: AccessControlExposeHeadersList, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    for item in value:
        SubElement(el, "Header").text = str(item)


def _deserialize_xml(el: Element) -> AccessControlExposeHeadersList:
    out: AccessControlExposeHeadersList = []
    for child in el.findall("Header"):
        out.append(str(child.text or ""))
    return out


def _serialize_xml_flat(
    value: AccessControlExposeHeadersList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        SubElement(parent, tag).text = str(item)


def _deserialize_xml_flat(parent: Element, tag: str) -> AccessControlExposeHeadersList:
    out: AccessControlExposeHeadersList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
