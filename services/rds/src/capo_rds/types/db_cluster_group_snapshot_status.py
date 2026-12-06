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
def to_query_text(value: DBClusterGroupSnapshotStatus) -> str:
    return value


def from_query_text(text: str) -> DBClusterGroupSnapshotStatus:
    return cast(DBClusterGroupSnapshotStatus, text)


def serialize_query(
    value: DBClusterGroupSnapshotStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DBClusterGroupSnapshotStatus:
    return from_query_text(el.text or "")
