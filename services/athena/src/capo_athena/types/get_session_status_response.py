"""Generated from Smithy shape ``com.amazonaws.athena#GetSessionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.session_id
    import capo_athena.types.session_status


class GetSessionStatusResponse(TypedDict, closed=True):
    session_id: NotRequired["capo_athena.types.session_id.SessionId"]
    """<p>The session ID.</p>"""
    status: NotRequired["capo_athena.types.session_status.SessionStatus"]
    """<p>Contains information about the status of the session.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSessionStatusResponse) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["SessionId"] = value["session_id"]
    if "status" in value:
        import capo_athena.types.session_status

        out["Status"] = capo_athena.types.session_status.serialize_json(value["status"])
    return out


def deserialize_json(data: dict) -> GetSessionStatusResponse:
    out: GetSessionStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("Status") is not None:
        import capo_athena.types.session_status

        out["status"] = capo_athena.types.session_status.deserialize_json(
            data["Status"]
        )
    return out
