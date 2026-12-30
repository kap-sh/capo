"""Generated from Smithy shape ``com.amazonaws.elasticache#SecurityGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.security_group_membership

SecurityGroupMembershipList: TypeAlias = list[
    "capo_elasticache.types.security_group_membership.SecurityGroupMembership"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> SecurityGroupMembershipList:
    import capo_elasticache.types.security_group_membership

    out: SecurityGroupMembershipList = []
    for child in el.findall("member"):
        out.append(
            capo_elasticache.types.security_group_membership.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> SecurityGroupMembershipList:
    import capo_elasticache.types.security_group_membership

    out: SecurityGroupMembershipList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.security_group_membership.deserialize_query(child)
        )
    return out
