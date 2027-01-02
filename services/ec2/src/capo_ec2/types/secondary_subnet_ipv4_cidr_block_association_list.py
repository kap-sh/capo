"""Generated from Smithy shape ``com.amazonaws.ec2#SecondarySubnetIpv4CidrBlockAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_subnet_ipv4_cidr_block_association

SecondarySubnetIpv4CidrBlockAssociationList: TypeAlias = list[
    "capo_ec2.types.secondary_subnet_ipv4_cidr_block_association.SecondarySubnetIpv4CidrBlockAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SecondarySubnetIpv4CidrBlockAssociationList:
    import capo_ec2.types.secondary_subnet_ipv4_cidr_block_association

    out: SecondarySubnetIpv4CidrBlockAssociationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.secondary_subnet_ipv4_cidr_block_association._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> SecondarySubnetIpv4CidrBlockAssociationList:
    import capo_ec2.types.secondary_subnet_ipv4_cidr_block_association

    out: SecondarySubnetIpv4CidrBlockAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.secondary_subnet_ipv4_cidr_block_association._deserialize_ec2_query(
                child
            )
        )
    return out
