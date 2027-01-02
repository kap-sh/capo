"""Generated from Smithy shape ``com.amazonaws.ec2#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.region

RegionList: TypeAlias = list["capo_ec2.types.region.Region"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RegionList:
    import capo_ec2.types.region

    out: RegionList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.region._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RegionList:
    import capo_ec2.types.region

    out: RegionList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.region._deserialize_ec2_query(child))
    return out
