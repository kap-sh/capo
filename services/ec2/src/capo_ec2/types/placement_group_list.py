"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.placement_group

PlacementGroupList: TypeAlias = list["capo_ec2.types.placement_group.PlacementGroup"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PlacementGroupList:
    import capo_ec2.types.placement_group

    out: PlacementGroupList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.placement_group._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PlacementGroupList:
    import capo_ec2.types.placement_group

    out: PlacementGroupList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.placement_group._deserialize_ec2_query(child))
    return out
