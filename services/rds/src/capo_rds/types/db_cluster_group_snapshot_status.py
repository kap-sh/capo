"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupSnapshotStatus: TypeAlias = Literal[
    "available",
    "creating",
    "deleting",
    "failed",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DBClusterGroupSnapshotStatus:
    return cast(DBClusterGroupSnapshotStatus, text)


def deserialize_query(el: Element) -> DBClusterGroupSnapshotStatus:
    return from_query_text(el.text or "")
