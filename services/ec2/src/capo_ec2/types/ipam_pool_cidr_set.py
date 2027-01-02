"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolCidrSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_cidr

IpamPoolCidrSet: TypeAlias = list["capo_ec2.types.ipam_pool_cidr.IpamPoolCidr"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPoolCidrSet:
    import capo_ec2.types.ipam_pool_cidr

    out: IpamPoolCidrSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_pool_cidr._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamPoolCidrSet:
    import capo_ec2.types.ipam_pool_cidr

    out: IpamPoolCidrSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_pool_cidr._deserialize_ec2_query(child))
    return out
