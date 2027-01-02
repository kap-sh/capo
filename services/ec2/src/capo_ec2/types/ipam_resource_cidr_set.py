"""Generated from Smithy shape ``com.amazonaws.ec2#IpamResourceCidrSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_resource_cidr

IpamResourceCidrSet: TypeAlias = list[
    "capo_ec2.types.ipam_resource_cidr.IpamResourceCidr"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamResourceCidrSet:
    import capo_ec2.types.ipam_resource_cidr

    out: IpamResourceCidrSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_resource_cidr._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamResourceCidrSet:
    import capo_ec2.types.ipam_resource_cidr

    out: IpamResourceCidrSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_resource_cidr._deserialize_ec2_query(child))
    return out
