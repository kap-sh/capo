"""Generated from Smithy shape ``com.amazonaws.redshift#ZeroETLIntegrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ZeroETLIntegrationStatus: TypeAlias = Literal[
    "creating",
    "active",
    "modifying",
    "failed",
    "deleting",
    "syncing",
    "needs_attention",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ZeroETLIntegrationStatus:
    return cast(ZeroETLIntegrationStatus, text)


def deserialize_query(el: Element) -> ZeroETLIntegrationStatus:
    return from_query_text(el.text or "")
