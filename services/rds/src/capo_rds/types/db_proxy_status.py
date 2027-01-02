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
def _from_query_text(text: str) -> DBProxyStatus:
    return cast(DBProxyStatus, text)


def _deserialize_query(el: Element) -> DBProxyStatus:
    return _from_query_text(el.text or "")
