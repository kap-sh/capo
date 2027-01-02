"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.node_snapshot

NodeSnapshotList: TypeAlias = list["capo_elasticache.types.node_snapshot.NodeSnapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NodeSnapshotList:
    import capo_elasticache.types.node_snapshot

    out: NodeSnapshotList = []
    for child in el.findall("NodeSnapshot"):
        out.append(capo_elasticache.types.node_snapshot._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> NodeSnapshotList:
    import capo_elasticache.types.node_snapshot

    out: NodeSnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.node_snapshot._deserialize_query(child))
    return out
