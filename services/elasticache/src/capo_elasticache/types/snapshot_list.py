"""Generated from Smithy shape ``com.amazonaws.elasticache#SnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.snapshot

SnapshotList: TypeAlias = list["capo_elasticache.types.snapshot.Snapshot"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SnapshotList:
    import capo_elasticache.types.snapshot

    out: SnapshotList = []
    for child in el.findall("Snapshot"):
        out.append(capo_elasticache.types.snapshot._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SnapshotList:
    import capo_elasticache.types.snapshot

    out: SnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.snapshot._deserialize_query(child))
    return out
