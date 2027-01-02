"""Generated from Smithy shape ``com.amazonaws.ec2#CidrBlockSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cidr_block

CidrBlockSet: TypeAlias = list["capo_ec2.types.cidr_block.CidrBlock"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CidrBlockSet:
    import capo_ec2.types.cidr_block

    out: CidrBlockSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.cidr_block._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> CidrBlockSet:
    import capo_ec2.types.cidr_block

    out: CidrBlockSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.cidr_block._deserialize_ec2_query(child))
    return out
