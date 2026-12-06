"""Generated from Smithy shape ``com.amazonaws.rds#DataGroupStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DataGroupStatus: TypeAlias = Literal[
    "creating",
    "create-failed",
    "active",
    "inaccessible-encryption-credentials",
    "preparing-for-move",
    "cancelling-move",
    "ready-to-move",
    "move-in-progress",
    "deleting",
    "restoring",
    "modifying",
]


# --- awsQuery ser/de ---
def to_query_text(value: DataGroupStatus) -> str:
    return value


def from_query_text(text: str) -> DataGroupStatus:
    return cast(DataGroupStatus, text)


def serialize_query(
    value: DataGroupStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DataGroupStatus:
    return from_query_text(el.text or "")
