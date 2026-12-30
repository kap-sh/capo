"""Generated from Smithy shape ``com.amazonaws.neptune#DBSecurityGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_security_group_membership

DBSecurityGroupMembershipList: TypeAlias = list[
    "capo_neptune.types.db_security_group_membership.DBSecurityGroupMembership"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBSecurityGroupMembershipList:
    import capo_neptune.types.db_security_group_membership

    out: DBSecurityGroupMembershipList = []
    for child in el.findall("DBSecurityGroup"):
        out.append(
            capo_neptune.types.db_security_group_membership.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DBSecurityGroupMembershipList:
    import capo_neptune.types.db_security_group_membership

    out: DBSecurityGroupMembershipList = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.db_security_group_membership.deserialize_query(child)
        )
    return out
