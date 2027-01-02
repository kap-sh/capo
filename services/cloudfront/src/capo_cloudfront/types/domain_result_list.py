"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainResultList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.domain_result

DomainResultList: TypeAlias = list["capo_cloudfront.types.domain_result.DomainResult"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DomainResultList:
    import capo_cloudfront.types.domain_result

    out: DomainResultList = []
    for child in el.findall("member"):
        out.append(capo_cloudfront.types.domain_result._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DomainResultList:
    import capo_cloudfront.types.domain_result

    out: DomainResultList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.domain_result._deserialize_xml(child))
    return out
