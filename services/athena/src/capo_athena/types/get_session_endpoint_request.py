"""Generated from Smithy shape ``com.amazonaws.athena#GetSessionEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.session_id


class GetSessionEndpointRequest(TypedDict, closed=True):
    session_id: "capo_athena.types.session_id.SessionId"
    """<p>The session ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSessionEndpointRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSessionEndpointRequest:
    out: GetSessionEndpointRequest = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    else:
        out["session_id"] = ""
    return out
