"""Generated from Smithy shape ``com.amazonaws.ec2#ByoipCidrSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.byoip_cidr

ByoipCidrSet: TypeAlias = list["capo_ec2.types.byoip_cidr.ByoipCidr"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ByoipCidrSet:
    import capo_ec2.types.byoip_cidr

    out: ByoipCidrSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.byoip_cidr._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ByoipCidrSet:
    import capo_ec2.types.byoip_cidr

    out: ByoipCidrSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.byoip_cidr._deserialize_ec2_query(child))
    return out
