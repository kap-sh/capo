"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPublicAddressTagList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_public_address_tag

IpamPublicAddressTagList: TypeAlias = list[
    "capo_ec2.types.ipam_public_address_tag.IpamPublicAddressTag"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPublicAddressTagList:
    import capo_ec2.types.ipam_public_address_tag

    out: IpamPublicAddressTagList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_public_address_tag._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamPublicAddressTagList:
    import capo_ec2.types.ipam_public_address_tag

    out: IpamPublicAddressTagList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_public_address_tag._deserialize_ec2_query(child))
    return out
