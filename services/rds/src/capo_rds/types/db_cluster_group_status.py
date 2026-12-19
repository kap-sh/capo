"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupStatus: TypeAlias = Literal[
    "creating",
    "available",
    "deleting",
    "modifying",
    "incompatible-restore",
    "upgrading",
]


# --- awsQuery ser/de ---
def to_query_text(value: DBClusterGroupStatus) -> str:
    return value


def from_query_text(text: str) -> DBClusterGroupStatus:
    return cast(DBClusterGroupStatus, text)


def serialize_query(
    value: DBClusterGroupStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DBClusterGroupStatus:
    return from_query_text(el.text or "")
