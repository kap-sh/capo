"""Generated from Smithy shape ``com.amazonaws.athena#GetSessionStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.session_id


class GetSessionStatusRequest(TypedDict, closed=True):
    session_id: "capo_athena.types.session_id.SessionId"
    """<p>The session ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSessionStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSessionStatusRequest:
    out: GetSessionStatusRequest = {}  # type: ignore[typeddict-item]
    return out
