"""Generated from Smithy shape ``com.amazonaws.cloudfront#KeyPairIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string

KeyPairIdList: TypeAlias = list["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KeyPairIdList:
    out: KeyPairIdList = []
    for child in el.findall("KeyPairId"):
        out.append(str(child.text or ""))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> KeyPairIdList:
    out: KeyPairIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
