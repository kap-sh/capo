"""Generated from Smithy shape ``com.amazonaws.inspector2#StopCisSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.stop_cis_session_message
    import capo_inspector2.types.uuid


class StopCisSessionRequest(TypedDict, closed=True):
    scan_job_id: "capo_inspector2.types.uuid.UUID"
    """<p>A unique identifier for the scan job.</p>"""
    session_token: "capo_inspector2.types.uuid.UUID"
    """<p>The unique token that identifies the CIS session.</p>"""
    message: "capo_inspector2.types.stop_cis_session_message.StopCisSessionMessage"
    """<p>The stop CIS session message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopCisSessionRequest) -> dict:
    out: dict = {}
    out["scanJobId"] = value["scan_job_id"]
    out["sessionToken"] = value["session_token"]
    import capo_inspector2.types.stop_cis_session_message

    out["message"] = capo_inspector2.types.stop_cis_session_message._serialize_json(
        value["message"]
    )
    return out
