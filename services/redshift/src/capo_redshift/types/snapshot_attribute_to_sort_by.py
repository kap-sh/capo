"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotAttributeToSortBy``."""

from typing import Literal, TypeAlias

SnapshotAttributeToSortBy: TypeAlias = Literal[
    "SOURCE_TYPE",
    "TOTAL_SIZE",
    "CREATE_TIME",
]


# --- awsQuery ser/de ---
def to_query_text(value: SnapshotAttributeToSortBy) -> str:
    return value


def serialize_query(
    value: SnapshotAttributeToSortBy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
