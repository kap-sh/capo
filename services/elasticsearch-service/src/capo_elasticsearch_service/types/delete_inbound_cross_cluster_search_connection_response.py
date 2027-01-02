"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeleteInboundCrossClusterSearchConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.inbound_cross_cluster_search_connection


class DeleteInboundCrossClusterSearchConnectionResponse(TypedDict, closed=True):
    cross_cluster_search_connection: NotRequired[
        "capo_elasticsearch_service.types.inbound_cross_cluster_search_connection.InboundCrossClusterSearchConnection"
    ]
    """<p>Specifies the <code><a>InboundCrossClusterSearchConnection</a></code> of deleted inbound connection. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteInboundCrossClusterSearchConnectionResponse:
    out: DeleteInboundCrossClusterSearchConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrossClusterSearchConnection") is not None:
        import capo_elasticsearch_service.types.inbound_cross_cluster_search_connection

        out["cross_cluster_search_connection"] = (
            capo_elasticsearch_service.types.inbound_cross_cluster_search_connection._deserialize_json(
                data["CrossClusterSearchConnection"]
            )
        )
    return out
