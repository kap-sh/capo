"""Generated from Smithy shape ``com.amazonaws.context#MessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.message

MessageList: TypeAlias = list["capo_context.types.message.Message"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MessageList) -> list:
    import capo_context.types.message

    out: list = []
    for item in value:
        out.append(capo_context.types.message._serialize_cbor(item))
    return out


def _redact_sensitive(value: MessageList) -> list[Any]:
    import capo_context.types.message

    return [capo_context.types.message._redact_sensitive(item) for item in value]
