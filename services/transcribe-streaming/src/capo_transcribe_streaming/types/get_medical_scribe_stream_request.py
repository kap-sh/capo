"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#GetMedicalScribeStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.session_id


class GetMedicalScribeStreamRequest(TypedDict, closed=True):
    session_id: "capo_transcribe_streaming.types.session_id.SessionId"
    """<p>The identifier of the HealthScribe streaming session you want information about.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMedicalScribeStreamRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMedicalScribeStreamRequest:
    out: GetMedicalScribeStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    else:
        out["session_id"] = ""
    return out
