"""Generated from Smithy shape ``com.amazonaws.assurance#ChatInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_input_content
    import capo_assurance.types.chat_sequence_number
    import capo_assurance.types.chat_session_id
    import capo_assurance.types.environment_arn


class ChatInput(TypedDict, closed=True):
    message: "capo_assurance.types.chat_input_content.ChatInputContent"
    """<p>The chat message to send to the AWS Assurance agent.</p>"""
    session_id: NotRequired["capo_assurance.types.chat_session_id.ChatSessionId"]
    """<p>The session to continue. Pass the <code>sessionId</code> returned by a previous <code>Chat</code> call to continue that session. If you omit it, AWS Assurance starts a new session. If the session doesn't exist or has expired, the operation returns <code>ResourceNotFoundException</code>. If the format isn't valid, the operation returns <code>ValidationException</code>.</p>"""
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    expected_sequence_number: NotRequired[
        "capo_assurance.types.chat_sequence_number.ChatSequenceNumber"
    ]
    """<p>The sequence number of the last message you received. If the service detects a more recent sequence number, the request fails with <code>ConflictException</code>, indicating a concurrent update.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatInput) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    out["environmentArn"] = value["environment_arn"]
    if "expected_sequence_number" in value:
        out["expectedSequenceNumber"] = value["expected_sequence_number"]
    return out


def deserialize_cbor(data: dict) -> ChatInput:
    out: ChatInput = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("expectedSequenceNumber") is not None:
        out["expected_sequence_number"] = data["expectedSequenceNumber"]
    return out


def redact_sensitive(value: ChatInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
