"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#SupportedTierList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.supported_tier

SupportedTierList: TypeAlias = list[
    "capo_elastic_beanstalk.types.supported_tier.SupportedTier"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SupportedTierList:
    out: SupportedTierList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SupportedTierList:
    out: SupportedTierList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
