"""Generated from Smithy shape ``com.amazonaws.assurance#ChatChunkEvent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_content


class ChatChunkEvent(TypedDict, closed=True):
    message: NotRequired["capo_assurance.types.chat_content.ChatContent"]
    """<p>The chunk text content.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatChunkEvent) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ChatChunkEvent:
    out: ChatChunkEvent = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


def redact_sensitive(value: ChatChunkEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    return out
