"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheSecurityGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_security_group_membership

CacheSecurityGroupMembershipList: TypeAlias = list[
    "capo_elasticache.types.cache_security_group_membership.CacheSecurityGroupMembership"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheSecurityGroupMembershipList:
    import capo_elasticache.types.cache_security_group_membership

    out: CacheSecurityGroupMembershipList = []
    for child in el.findall("CacheSecurityGroup"):
        out.append(
            capo_elasticache.types.cache_security_group_membership._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> CacheSecurityGroupMembershipList:
    import capo_elasticache.types.cache_security_group_membership

    out: CacheSecurityGroupMembershipList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.cache_security_group_membership._deserialize_query(
                child
            )
        )
    return out
