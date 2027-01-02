"""Generated from Smithy shape ``com.amazonaws.s3#CommonPrefixList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.common_prefix

CommonPrefixList: TypeAlias = list["capo_s3.types.common_prefix.CommonPrefix"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CommonPrefixList:
    import capo_s3.types.common_prefix

    out: CommonPrefixList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.common_prefix._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> CommonPrefixList:
    import capo_s3.types.common_prefix

    out: CommonPrefixList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.common_prefix._deserialize_xml(child))
    return out
