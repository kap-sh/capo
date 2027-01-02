"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_tag

IpamResourceTagList: TypeAlias = list[
    "capo_ec2.types.ipam_resource_tag.IpamResourceTag"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamResourceTagList:
    import capo_ec2.types.ipam_resource_tag

    out: IpamResourceTagList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_resource_tag._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamResourceTagList:
    import capo_ec2.types.ipam_resource_tag

    out: IpamResourceTagList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_resource_tag._deserialize_ec2_query(child))
    return out
