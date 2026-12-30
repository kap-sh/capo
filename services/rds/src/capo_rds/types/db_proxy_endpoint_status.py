"""Generated from Smithy shape ``com.amazonaws.rds#DBProxyEndpointStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBProxyEndpointStatus: TypeAlias = Literal[
    "available",
    "modifying",
    "incompatible-network",
    "insufficient-resource-limits",
    "creating",
    "deleting",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DBProxyEndpointStatus:
    return cast(DBProxyEndpointStatus, text)


def deserialize_query(el: Element) -> DBProxyEndpointStatus:
    return from_query_text(el.text or "")
