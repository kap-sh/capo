"""Generated from Smithy shape ``com.amazonaws.ec2#PoolCidrBlocksSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.pool_cidr_block

PoolCidrBlocksSet: TypeAlias = list["capo_ec2.types.pool_cidr_block.PoolCidrBlock"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PoolCidrBlocksSet:
    import capo_ec2.types.pool_cidr_block

    out: PoolCidrBlocksSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.pool_cidr_block._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> PoolCidrBlocksSet:
    import capo_ec2.types.pool_cidr_block

    out: PoolCidrBlocksSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.pool_cidr_block._deserialize_ec2_query(child))
    return out
