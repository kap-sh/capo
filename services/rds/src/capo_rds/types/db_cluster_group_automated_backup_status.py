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
def from_query_text(text: str) -> DBClusterGroupAutomatedBackupStatus:
    return cast(DBClusterGroupAutomatedBackupStatus, text)


def deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupStatus:
    return from_query_text(el.text or "")
