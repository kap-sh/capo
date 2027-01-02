"""Generated from Smithy shape ``com.amazonaws.opensearch#OutboundConnections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.outbound_connection

OutboundConnections: TypeAlias = list[
    "capo_opensearch.types.outbound_connection.OutboundConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OutboundConnections:
    import capo_opensearch.types.outbound_connection

    out: OutboundConnections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.outbound_connection._deserialize_json(item))
    return out
