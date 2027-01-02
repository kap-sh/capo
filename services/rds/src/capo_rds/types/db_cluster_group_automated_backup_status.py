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
def _from_query_text(text: str) -> DBClusterGroupAutomatedBackupStatus:
    return cast(DBClusterGroupAutomatedBackupStatus, text)


def _deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupStatus:
    return _from_query_text(el.text or "")
