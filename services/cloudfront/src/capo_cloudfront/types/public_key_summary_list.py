"""Generated from Smithy shape ``com.amazonaws.cloudfront#PublicKeySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.public_key_summary

PublicKeySummaryList: TypeAlias = list[
    "capo_cloudfront.types.public_key_summary.PublicKeySummary"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> PublicKeySummaryList:
    import capo_cloudfront.types.public_key_summary

    out: PublicKeySummaryList = []
    for child in el.findall("PublicKeySummary"):
        out.append(capo_cloudfront.types.public_key_summary.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> PublicKeySummaryList:
    import capo_cloudfront.types.public_key_summary

    out: PublicKeySummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.public_key_summary.deserialize_xml(child))
    return out
