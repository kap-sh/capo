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
def _from_query_text(text: str) -> DataGroupStatus:
    return cast(DataGroupStatus, text)


def _deserialize_query(el: Element) -> DataGroupStatus:
    return _from_query_text(el.text or "")
