"""Generated from Smithy shape ``com.amazonaws.opensearch#NodeStatus``."""

from typing import Literal, TypeAlias, cast

NodeStatus: TypeAlias = Literal[
    "Active",
    "StandBy",
    "NotAvailable",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> NodeStatus:
    return cast(NodeStatus, data)
