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
def _from_query_text(text: str) -> IntegrationStatus:
    return cast(IntegrationStatus, text)


def _deserialize_query(el: Element) -> IntegrationStatus:
    return _from_query_text(el.text or "")
