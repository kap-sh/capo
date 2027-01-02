"""Generated from Smithy shape ``com.amazonaws.cloudfront#AliasICPRecordals``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.alias_icp_recordal

AliasICPRecordals: TypeAlias = list[
    "capo_cloudfront.types.alias_icp_recordal.AliasICPRecordal"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AliasICPRecordals:
    import capo_cloudfront.types.alias_icp_recordal

    out: AliasICPRecordals = []
    for child in el.findall("AliasICPRecordal"):
        out.append(capo_cloudfront.types.alias_icp_recordal._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AliasICPRecordals:
    import capo_cloudfront.types.alias_icp_recordal

    out: AliasICPRecordals = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.alias_icp_recordal._deserialize_xml(child))
    return out
