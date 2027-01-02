"""Generated from Smithy shape ``com.amazonaws.elasticache#GlobalReplicationGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.global_replication_group

GlobalReplicationGroupList: TypeAlias = list[
    "capo_elasticache.types.global_replication_group.GlobalReplicationGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalReplicationGroupList:
    import capo_elasticache.types.global_replication_group

    out: GlobalReplicationGroupList = []
    for child in el.findall("GlobalReplicationGroup"):
        out.append(
            capo_elasticache.types.global_replication_group._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> GlobalReplicationGroupList:
    import capo_elasticache.types.global_replication_group

    out: GlobalReplicationGroupList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.global_replication_group._deserialize_query(child)
        )
    return out
