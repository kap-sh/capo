"""Generated from Smithy shape ``com.amazonaws.ssm#TerminateSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.session_id


class TerminateSessionRequest(TypedDict, closed=True):
    session_id: "capo_ssm.types.session_id.SessionId"
    """<p>The ID of the session to terminate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TerminateSessionRequest) -> dict:
    out: dict = {}
    out["SessionId"] = value["session_id"]
    return out
