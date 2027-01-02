"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupSnapshotType: TypeAlias = Literal[
    "manual",
    "automated",
    "awsbackup",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DBClusterGroupSnapshotType) -> str:
    return value


def _from_query_text(text: str) -> DBClusterGroupSnapshotType:
    return cast(DBClusterGroupSnapshotType, text)


def _serialize_query(
    value: DBClusterGroupSnapshotType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DBClusterGroupSnapshotType:
    return _from_query_text(el.text or "")
