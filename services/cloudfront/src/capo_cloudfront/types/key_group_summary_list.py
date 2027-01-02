"""Generated from Smithy shape ``com.amazonaws.cloudfront#KeyGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.key_group_summary

KeyGroupSummaryList: TypeAlias = list[
    "capo_cloudfront.types.key_group_summary.KeyGroupSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KeyGroupSummaryList:
    import capo_cloudfront.types.key_group_summary

    out: KeyGroupSummaryList = []
    for child in el.findall("KeyGroupSummary"):
        out.append(capo_cloudfront.types.key_group_summary._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> KeyGroupSummaryList:
    import capo_cloudfront.types.key_group_summary

    out: KeyGroupSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.key_group_summary._deserialize_xml(child))
    return out
