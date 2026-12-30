"""Generated from Smithy shape ``com.amazonaws.rds#IntegrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

IntegrationStatus: TypeAlias = Literal[
    "creating",
    "active",
    "modifying",
    "failed",
    "deleting",
    "syncing",
    "needs_attention",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> IntegrationStatus:
    return cast(IntegrationStatus, text)


def deserialize_query(el: Element) -> IntegrationStatus:
    return from_query_text(el.text or "")
