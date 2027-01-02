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
def _from_query_text(text: str) -> RoutingEndpointStatus:
    return cast(RoutingEndpointStatus, text)


def _deserialize_query(el: Element) -> RoutingEndpointStatus:
    return _from_query_text(el.text or "")
