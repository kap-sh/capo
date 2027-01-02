"""Generated from Smithy shape ``com.amazonaws.athena#GetSessionEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.session_id


class GetSessionEndpointRequest(TypedDict, closed=True):
    session_id: "capo_athena.types.session_id.SessionId"
    """<p>The session ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSessionEndpointRequest) -> dict:
    out: dict = {}
    return out
