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
def to_query_text(value: RoutingEndpointStatus) -> str:
    return value


def from_query_text(text: str) -> RoutingEndpointStatus:
    return cast(RoutingEndpointStatus, text)


def serialize_query(
    value: RoutingEndpointStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> RoutingEndpointStatus:
    return from_query_text(el.text or "")
