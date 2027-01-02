"""Generated from Smithy shape ``com.amazonaws.ec2#SupportedRegionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.supported_region_detail

SupportedRegionSet: TypeAlias = list[
    "capo_ec2.types.supported_region_detail.SupportedRegionDetail"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SupportedRegionSet:
    import capo_ec2.types.supported_region_detail

    out: SupportedRegionSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.supported_region_detail._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SupportedRegionSet:
    import capo_ec2.types.supported_region_detail

    out: SupportedRegionSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.supported_region_detail._deserialize_ec2_query(child))
    return out
