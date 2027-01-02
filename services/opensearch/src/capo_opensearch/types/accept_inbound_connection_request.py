"""Generated from Smithy shape ``com.amazonaws.opensearch#AcceptInboundConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.connection_id


class AcceptInboundConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_opensearch.types.connection_id.ConnectionId"
    """<p>The ID of the inbound connection to accept.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptInboundConnectionRequest) -> dict:
    out: dict = {}
    return out
