"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterSnapshotAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_snapshot_attribute

DBClusterSnapshotAttributeList: TypeAlias = list[
    "capo_neptune.types.db_cluster_snapshot_attribute.DBClusterSnapshotAttribute"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterSnapshotAttributeList:
    import capo_neptune.types.db_cluster_snapshot_attribute

    out: DBClusterSnapshotAttributeList = []
    for child in el.findall("DBClusterSnapshotAttribute"):
        out.append(
            capo_neptune.types.db_cluster_snapshot_attribute._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterSnapshotAttributeList:
    import capo_neptune.types.db_cluster_snapshot_attribute

    out: DBClusterSnapshotAttributeList = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.db_cluster_snapshot_attribute._deserialize_query(child)
        )
    return out
