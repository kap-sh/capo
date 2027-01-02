"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.function_association

FunctionAssociationList: TypeAlias = list[
    "capo_cloudfront.types.function_association.FunctionAssociation"
]


# --- restXml ser/de ---
def _serialize_xml(value: FunctionAssociationList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_cloudfront.types.function_association

        capo_cloudfront.types.function_association._serialize_xml(
            item, el, "FunctionAssociation"
        )


def _deserialize_xml(el: Element) -> FunctionAssociationList:
    import capo_cloudfront.types.function_association

    out: FunctionAssociationList = []
    for child in el.findall("FunctionAssociation"):
        out.append(capo_cloudfront.types.function_association._deserialize_xml(child))
    return out


def _serialize_xml_flat(
    value: FunctionAssociationList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_cloudfront.types.function_association

        capo_cloudfront.types.function_association._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> FunctionAssociationList:
    import capo_cloudfront.types.function_association

    out: FunctionAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.function_association._deserialize_xml(child))
    return out
