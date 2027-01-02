"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPolicySet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_policy

IpamPolicySet: TypeAlias = list["capo_ec2.types.ipam_policy.IpamPolicy"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPolicySet:
    import capo_ec2.types.ipam_policy

    out: IpamPolicySet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.ipam_policy._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> IpamPolicySet:
    import capo_ec2.types.ipam_policy

    out: IpamPolicySet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.ipam_policy._deserialize_ec2_query(child))
    return out
