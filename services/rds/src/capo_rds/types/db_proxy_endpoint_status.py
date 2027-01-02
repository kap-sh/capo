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
def _from_query_text(text: str) -> DBProxyEndpointStatus:
    return cast(DBProxyEndpointStatus, text)


def _deserialize_query(el: Element) -> DBProxyEndpointStatus:
    return _from_query_text(el.text or "")
