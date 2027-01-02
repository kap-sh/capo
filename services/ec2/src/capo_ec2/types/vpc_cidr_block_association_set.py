"""Generated from Smithy shape ``com.amazonaws.ec2#VpcCidrBlockAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_cidr_block_association

VpcCidrBlockAssociationSet: TypeAlias = list[
    "capo_ec2.types.vpc_cidr_block_association.VpcCidrBlockAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcCidrBlockAssociationSet:
    import capo_ec2.types.vpc_cidr_block_association

    out: VpcCidrBlockAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.vpc_cidr_block_association._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> VpcCidrBlockAssociationSet:
    import capo_ec2.types.vpc_cidr_block_association

    out: VpcCidrBlockAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.vpc_cidr_block_association._deserialize_ec2_query(child)
        )
    return out
