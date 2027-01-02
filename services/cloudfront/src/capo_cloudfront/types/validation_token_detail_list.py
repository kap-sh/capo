"""Generated from Smithy shape ``com.amazonaws.cloudfront#ValidationTokenDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.validation_token_detail

ValidationTokenDetailList: TypeAlias = list[
    "capo_cloudfront.types.validation_token_detail.ValidationTokenDetail"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ValidationTokenDetailList:
    import capo_cloudfront.types.validation_token_detail

    out: ValidationTokenDetailList = []
    for child in el.findall("member"):
        out.append(
            capo_cloudfront.types.validation_token_detail._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ValidationTokenDetailList:
    import capo_cloudfront.types.validation_token_detail

    out: ValidationTokenDetailList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.validation_token_detail._deserialize_xml(child)
        )
    return out
