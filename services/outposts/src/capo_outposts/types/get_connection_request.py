"""Generated from Smithy shape ``com.amazonaws.outposts#GetConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.connection_id


class GetConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_outposts.types.connection_id.ConnectionId"
    """<p> The ID of the connection. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConnectionRequest) -> dict:
    out: dict = {}
    return out
