"""Generated from Smithy shape ``com.amazonaws.rds#DBSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_snapshot

DBSnapshotList: TypeAlias = list["capo_rds.types.db_snapshot.DBSnapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSnapshotList:
    import capo_rds.types.db_snapshot

    out: DBSnapshotList = []
    for child in el.findall("DBSnapshot"):
        out.append(capo_rds.types.db_snapshot._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBSnapshotList:
    import capo_rds.types.db_snapshot

    out: DBSnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_snapshot._deserialize_query(child))
    return out
