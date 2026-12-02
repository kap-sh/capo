"""Generated from Smithy shape ``com.amazonaws.context#MessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.message

MessageList: TypeAlias = list["capo_context.types.message.Message"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MessageList) -> list:
    import capo_context.types.message

    out: list = []
    for item in value:
        out.append(capo_context.types.message.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> MessageList:
    import capo_context.types.message

    out: MessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.message.deserialize_cbor(item))
    return out


def redact_sensitive(value: MessageList) -> list[Any]:
    import capo_context.types.message

    return [capo_context.types.message.redact_sensitive(item) for item in value]
