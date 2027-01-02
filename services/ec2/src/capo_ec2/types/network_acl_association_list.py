"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkAclAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_acl_association

NetworkAclAssociationList: TypeAlias = list[
    "capo_ec2.types.network_acl_association.NetworkAclAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkAclAssociationList:
    import capo_ec2.types.network_acl_association

    out: NetworkAclAssociationList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.network_acl_association._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> NetworkAclAssociationList:
    import capo_ec2.types.network_acl_association

    out: NetworkAclAssociationList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.network_acl_association._deserialize_ec2_query(child))
    return out
