"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeUpdateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

NodeUpdateStatus: TypeAlias = Literal[
    "not-applied",
    "waiting-to-start",
    "in-progress",
    "stopping",
    "stopped",
    "complete",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> NodeUpdateStatus:
    return cast(NodeUpdateStatus, text)


def deserialize_query(el: Element) -> NodeUpdateStatus:
    return from_query_text(el.text or "")
