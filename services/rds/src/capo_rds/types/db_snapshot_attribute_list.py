"""Generated from Smithy shape ``com.amazonaws.rds#DBSnapshotAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_snapshot_attribute

DBSnapshotAttributeList: TypeAlias = list[
    "capo_rds.types.db_snapshot_attribute.DBSnapshotAttribute"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSnapshotAttributeList:
    import capo_rds.types.db_snapshot_attribute

    out: DBSnapshotAttributeList = []
    for child in el.findall("DBSnapshotAttribute"):
        out.append(capo_rds.types.db_snapshot_attribute._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBSnapshotAttributeList:
    import capo_rds.types.db_snapshot_attribute

    out: DBSnapshotAttributeList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_snapshot_attribute._deserialize_query(child))
    return out
