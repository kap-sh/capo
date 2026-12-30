"""Generated from Smithy shape ``com.amazonaws.rds#DBProxyStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBProxyStatus: TypeAlias = Literal[
    "available",
    "modifying",
    "incompatible-network",
    "insufficient-resource-limits",
    "creating",
    "deleting",
    "suspended",
    "suspending",
    "reactivating",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DBProxyStatus:
    return cast(DBProxyStatus, text)


def deserialize_query(el: Element) -> DBProxyStatus:
    return from_query_text(el.text or "")
