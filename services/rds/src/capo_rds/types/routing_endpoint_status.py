"""Generated from Smithy shape ``com.amazonaws.rds#RoutingEndpointStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

RoutingEndpointStatus: TypeAlias = Literal[
    "available",
    "modifying",
    "incompatible-network",
    "insufficient-resource-limits",
    "creating",
    "deleting",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> RoutingEndpointStatus:
    return cast(RoutingEndpointStatus, text)


def deserialize_query(el: Element) -> RoutingEndpointStatus:
    return from_query_text(el.text or "")
