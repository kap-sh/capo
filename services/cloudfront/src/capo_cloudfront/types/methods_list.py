"""Generated from Smithy shape ``com.amazonaws.cloudfront#MethodsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.method

MethodsList: TypeAlias = list["capo_cloudfront.types.method.Method"]


# --- restXml ser/de ---
def _serialize_xml(value: MethodsList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_cloudfront.types.method

        capo_cloudfront.types.method._serialize_xml(item, el, "Method")


def _deserialize_xml(el: Element) -> MethodsList:
    import capo_cloudfront.types.method

    out: MethodsList = []
    for child in el.findall("Method"):
        out.append(capo_cloudfront.types.method._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: MethodsList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_cloudfront.types.method

        capo_cloudfront.types.method._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> MethodsList:
    import capo_cloudfront.types.method

    out: MethodsList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.method._deserialize_xml(child))
    return out
