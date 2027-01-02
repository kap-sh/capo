"""Generated from Smithy shape ``com.amazonaws.cloudfront#LambdaFunctionAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.lambda_function_association

LambdaFunctionAssociationList: TypeAlias = list[
    "capo_cloudfront.types.lambda_function_association.LambdaFunctionAssociation"
]


# --- restXml ser/de ---
def _serialize_xml(
    value: LambdaFunctionAssociationList, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_cloudfront.types.lambda_function_association

        capo_cloudfront.types.lambda_function_association._serialize_xml(
            item, el, "LambdaFunctionAssociation"
        )


def _deserialize_xml(el: Element) -> LambdaFunctionAssociationList:
    import capo_cloudfront.types.lambda_function_association

    out: LambdaFunctionAssociationList = []
    for child in el.findall("LambdaFunctionAssociation"):
        out.append(
            capo_cloudfront.types.lambda_function_association._deserialize_xml(child)
        )
    return out


def _serialize_xml_flat(
    value: LambdaFunctionAssociationList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_cloudfront.types.lambda_function_association

        capo_cloudfront.types.lambda_function_association._serialize_xml(
            item, parent, tag
        )


def _deserialize_xml_flat(parent: Element, tag: str) -> LambdaFunctionAssociationList:
    import capo_cloudfront.types.lambda_function_association

    out: LambdaFunctionAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.lambda_function_association._deserialize_xml(child)
        )
    return out
