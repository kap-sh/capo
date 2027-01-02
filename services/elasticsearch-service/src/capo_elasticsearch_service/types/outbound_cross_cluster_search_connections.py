"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#OutboundCrossClusterSearchConnections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.outbound_cross_cluster_search_connection

OutboundCrossClusterSearchConnections: TypeAlias = list[
    "capo_elasticsearch_service.types.outbound_cross_cluster_search_connection.OutboundCrossClusterSearchConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OutboundCrossClusterSearchConnections:
    import capo_elasticsearch_service.types.outbound_cross_cluster_search_connection

    out: OutboundCrossClusterSearchConnections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elasticsearch_service.types.outbound_cross_cluster_search_connection._deserialize_json(
                item
            )
        )
    return out
