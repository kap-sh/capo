"""Generated from Smithy shape ``com.amazonaws.opensearch#DeleteOutboundConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.outbound_connection


class DeleteOutboundConnectionResponse(TypedDict, closed=True):
    connection: NotRequired[
        "capo_opensearch.types.outbound_connection.OutboundConnection"
    ]
    """<p>The deleted inbound connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteOutboundConnectionResponse:
    out: DeleteOutboundConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_opensearch.types.outbound_connection

        out["connection"] = capo_opensearch.types.outbound_connection._deserialize_json(
            data["Connection"]
        )
    return out
