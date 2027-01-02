"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeleteOutboundCrossClusterSearchConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.outbound_cross_cluster_search_connection


class DeleteOutboundCrossClusterSearchConnectionResponse(TypedDict, closed=True):
    cross_cluster_search_connection: NotRequired[
        "capo_elasticsearch_service.types.outbound_cross_cluster_search_connection.OutboundCrossClusterSearchConnection"
    ]
    """<p>Specifies the <code><a>OutboundCrossClusterSearchConnection</a></code> of deleted outbound connection. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteOutboundCrossClusterSearchConnectionResponse:
    out: DeleteOutboundCrossClusterSearchConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrossClusterSearchConnection") is not None:
        import capo_elasticsearch_service.types.outbound_cross_cluster_search_connection

        out["cross_cluster_search_connection"] = (
            capo_elasticsearch_service.types.outbound_cross_cluster_search_connection._deserialize_json(
                data["CrossClusterSearchConnection"]
            )
        )
    return out
