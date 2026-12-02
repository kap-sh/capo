"""Generated from Smithy shape ``com.amazonaws.assurance#ChatToolCallEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_content


class ChatToolCallEvent(TypedDict, closed=True):
    message: NotRequired["capo_assurance.types.chat_content.ChatContent"]
    """<p>The tool call message content.</p>"""
    event_description: NotRequired["str"]
    """<p>A human-readable description of the tool invocation.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatToolCallEvent) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    if "event_description" in value:
        out["eventDescription"] = value["event_description"]
    return out


def deserialize_cbor(data: dict) -> ChatToolCallEvent:
    out: ChatToolCallEvent = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("eventDescription") is not None:
        out["event_description"] = data["eventDescription"]
    return out


def redact_sensitive(value: ChatToolCallEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
