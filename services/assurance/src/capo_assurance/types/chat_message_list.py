"""Generated from Smithy shape ``com.amazonaws.assurance#ChatMessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.chat_message

ChatMessageList: TypeAlias = list["capo_assurance.types.chat_message.ChatMessage"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatMessageList) -> list:
    import capo_assurance.types.chat_message

    out: list = []
    for item in value:
        out.append(capo_assurance.types.chat_message.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ChatMessageList:
    import capo_assurance.types.chat_message

    out: ChatMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.chat_message.deserialize_cbor(item))
    return out


def redact_sensitive(value: ChatMessageList) -> list[Any]:
    import capo_assurance.types.chat_message

    return [capo_assurance.types.chat_message.redact_sensitive(item) for item in value]
