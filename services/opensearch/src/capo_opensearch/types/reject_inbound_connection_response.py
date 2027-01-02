"""Generated from Smithy shape ``com.amazonaws.opensearch#RejectInboundConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.inbound_connection


class RejectInboundConnectionResponse(TypedDict, closed=True):
    connection: NotRequired[
        "capo_opensearch.types.inbound_connection.InboundConnection"
    ]
    """<p>Contains details about the rejected inbound connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RejectInboundConnectionResponse:
    out: RejectInboundConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connection") is not None:
        import capo_opensearch.types.inbound_connection

        out["connection"] = capo_opensearch.types.inbound_connection._deserialize_json(
            data["Connection"]
        )
    return out
