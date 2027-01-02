"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InboundCrossClusterSearchConnections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.inbound_cross_cluster_search_connection

InboundCrossClusterSearchConnections: TypeAlias = list[
    "capo_elasticsearch_service.types.inbound_cross_cluster_search_connection.InboundCrossClusterSearchConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InboundCrossClusterSearchConnections:
    import capo_elasticsearch_service.types.inbound_cross_cluster_search_connection

    out: InboundCrossClusterSearchConnections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.inbound_cross_cluster_search_connection._deserialize_json(
                item
            )
        )
    return out
