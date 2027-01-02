"""Generated from Smithy shape ``com.amazonaws.ec2#IpamOperatingRegionSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_operating_region

IpamOperatingRegionSet: TypeAlias = list[
    "capo_ec2.types.ipam_operating_region.IpamOperatingRegion"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamOperatingRegionSet:
    import capo_ec2.types.ipam_operating_region

    out: IpamOperatingRegionSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_operating_region._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamOperatingRegionSet:
    import capo_ec2.types.ipam_operating_region

    out: IpamOperatingRegionSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_operating_region._deserialize_ec2_query(child))
    return out
