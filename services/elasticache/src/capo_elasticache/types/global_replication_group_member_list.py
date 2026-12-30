"""Generated from Smithy shape ``com.amazonaws.elasticache#GlobalReplicationGroupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.global_replication_group_member

GlobalReplicationGroupMemberList: TypeAlias = list[
    "capo_elasticache.types.global_replication_group_member.GlobalReplicationGroupMember"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> GlobalReplicationGroupMemberList:
    import capo_elasticache.types.global_replication_group_member

    out: GlobalReplicationGroupMemberList = []
    for child in el.findall("GlobalReplicationGroupMember"):
        out.append(
            capo_elasticache.types.global_replication_group_member.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> GlobalReplicationGroupMemberList:
    import capo_elasticache.types.global_replication_group_member

    out: GlobalReplicationGroupMemberList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.global_replication_group_member.deserialize_query(
                child
            )
        )
    return out
