"""Generated from Smithy shape ``com.amazonaws.opensearch#InboundConnections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.inbound_connection

InboundConnections: TypeAlias = list[
    "capo_opensearch.types.inbound_connection.InboundConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InboundConnections:
    import capo_opensearch.types.inbound_connection

    out: InboundConnections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.inbound_connection._deserialize_json(item))
    return out
