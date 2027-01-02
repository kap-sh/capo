"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterSecurityGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_security_group_membership

ClusterSecurityGroupMembershipList: TypeAlias = list[
    "capo_redshift.types.cluster_security_group_membership.ClusterSecurityGroupMembership"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterSecurityGroupMembershipList:
    import capo_redshift.types.cluster_security_group_membership

    out: ClusterSecurityGroupMembershipList = []
    for child in el.findall("ClusterSecurityGroup"):
        out.append(
            capo_redshift.types.cluster_security_group_membership._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ClusterSecurityGroupMembershipList:
    import capo_redshift.types.cluster_security_group_membership

    out: ClusterSecurityGroupMembershipList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.cluster_security_group_membership._deserialize_query(
                child
            )
        )
    return out
