"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionIdOwnerItemList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_id_owner

DistributionIdOwnerItemList: TypeAlias = list[
    "capo_cloudfront.types.distribution_id_owner.DistributionIdOwner"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DistributionIdOwnerItemList:
    import capo_cloudfront.types.distribution_id_owner

    out: DistributionIdOwnerItemList = []
    for child in el.findall("DistributionIdOwner"):
        out.append(capo_cloudfront.types.distribution_id_owner._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DistributionIdOwnerItemList:
    import capo_cloudfront.types.distribution_id_owner

    out: DistributionIdOwnerItemList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.distribution_id_owner._deserialize_xml(child))
    return out
