"""Generated from Smithy shape ``com.amazonaws.cloudfront#SignerList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.signer

SignerList: TypeAlias = list["capo_cloudfront.types.signer.Signer"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> SignerList:
    import capo_cloudfront.types.signer

    out: SignerList = []
    for child in el.findall("Signer"):
        out.append(capo_cloudfront.types.signer._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> SignerList:
    import capo_cloudfront.types.signer

    out: SignerList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.signer._deserialize_xml(child))
    return out
