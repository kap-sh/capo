"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackupStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupAutomatedBackupStatus: TypeAlias = Literal[
    "active",
    "retained",
    "deleting",
    "creating",
]


# --- awsQuery ser/de ---
def to_query_text(value: DBClusterGroupAutomatedBackupStatus) -> str:
    return value


def from_query_text(text: str) -> DBClusterGroupAutomatedBackupStatus:
    return cast(DBClusterGroupAutomatedBackupStatus, text)


def serialize_query(
    value: DBClusterGroupAutomatedBackupStatus,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupStatus:
    return from_query_text(el.text or "")
