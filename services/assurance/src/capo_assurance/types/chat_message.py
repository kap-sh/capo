"""Generated from Smithy shape ``com.amazonaws.assurance#ChatMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.chat_author
    import capo_assurance.types.chat_message_content
    import capo_assurance.types.chat_sequence_number


class ChatMessage(TypedDict, closed=True):
    author: "capo_assurance.types.chat_author.ChatAuthor"
    """<p>The principal that authored the message.</p>"""
    content: "capo_assurance.types.chat_message_content.ChatMessageContent"
    """<p>The message text content.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the message was created.</p>"""
    sequence_number: "capo_assurance.types.chat_sequence_number.ChatSequenceNumber"
    """<p>The position of this message in the session's sequence.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatMessage) -> dict:
    out: dict = {}
    import capo_assurance.types.chat_author

    out["author"] = capo_assurance.types.chat_author.serialize_cbor(value["author"])
    out["content"] = value["content"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    out["sequenceNumber"] = value["sequence_number"]
    return out


def deserialize_cbor(data: dict) -> ChatMessage:
    out: ChatMessage = {}  # type: ignore[typeddict-item]
    if data.get("author") is not None:
        import capo_assurance.types.chat_author

        out["author"] = capo_assurance.types.chat_author.deserialize_cbor(
            data["author"]
        )
    else:
        import typing

        out["author"] = typing.cast("capo_assurance.types.chat_author.ChatAuthor", "")
    if data.get("content") is not None:
        out["content"] = data["content"]
    else:
        out["content"] = ""
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    else:
        out["sequence_number"] = 0
    return out


def redact_sensitive(value: ChatMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
