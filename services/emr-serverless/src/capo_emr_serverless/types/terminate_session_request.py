"""Generated from Smithy shape ``com.amazonaws.emrserverless#TerminateSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.application_id
    import capo_emr_serverless.types.session_id


class TerminateSessionRequest(TypedDict, closed=True):
    application_id: "capo_emr_serverless.types.application_id.ApplicationId"
    """<p>The ID of the application that the session belongs to.</p>"""
    session_id: "capo_emr_serverless.types.session_id.SessionId"
    """<p>The ID of the session to terminate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TerminateSessionRequest) -> dict:
    out: dict = {}
    return out
