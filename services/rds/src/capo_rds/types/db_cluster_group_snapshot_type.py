"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupSnapshotType: TypeAlias = Literal[
    "manual",
    "automated",
    "awsbackup",
]


# --- awsQuery ser/de ---
def to_query_text(value: DBClusterGroupSnapshotType) -> str:
    return value


def from_query_text(text: str) -> DBClusterGroupSnapshotType:
    return cast(DBClusterGroupSnapshotType, text)


def serialize_query(
    value: DBClusterGroupSnapshotType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DBClusterGroupSnapshotType:
    return from_query_text(el.text or "")
