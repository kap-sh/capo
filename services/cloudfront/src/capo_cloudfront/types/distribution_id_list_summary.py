"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionIdListSummary``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string

DistributionIdListSummary: TypeAlias = list["capo_cloudfront.types.string.string"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DistributionIdListSummary:
    out: DistributionIdListSummary = []
    for child in el.findall("DistributionId"):
        out.append(str(child.text or ""))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DistributionIdListSummary:
    out: DistributionIdListSummary = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
