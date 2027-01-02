"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AcceptInboundCrossClusterSearchConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.cross_cluster_search_connection_id


class AcceptInboundCrossClusterSearchConnectionRequest(TypedDict, closed=True):
    cross_cluster_search_connection_id: "capo_elasticsearch_service.types.cross_cluster_search_connection_id.CrossClusterSearchConnectionId"
    """<p>The id of the inbound connection that you want to accept.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptInboundCrossClusterSearchConnectionRequest) -> dict:
    out: dict = {}
    return out
