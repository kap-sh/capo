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
def _from_query_text(text: str) -> DBClusterGroupSnapshotStatus:
    return cast(DBClusterGroupSnapshotStatus, text)


def _deserialize_query(el: Element) -> DBClusterGroupSnapshotStatus:
    return _from_query_text(el.text or "")
