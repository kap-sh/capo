"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.subnet_association

SubnetAssociationList: TypeAlias = list[
    "capo_ec2.types.subnet_association.SubnetAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SubnetAssociationList:
    import capo_ec2.types.subnet_association

    out: SubnetAssociationList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.subnet_association._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> SubnetAssociationList:
    import capo_ec2.types.subnet_association

    out: SubnetAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.subnet_association._deserialize_ec2_query(child))
    return out
