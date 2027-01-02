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
def _from_query_text(text: str) -> DBClusterGroupStatus:
    return cast(DBClusterGroupStatus, text)


def _deserialize_query(el: Element) -> DBClusterGroupStatus:
    return _from_query_text(el.text or "")
