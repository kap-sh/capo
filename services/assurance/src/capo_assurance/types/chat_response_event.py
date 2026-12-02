"""Generated from Smithy shape ``com.amazonaws.assurance#ChatResponseEvent``."""

from typing_extensions import TypedDict


class ChatResponseEvent(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ChatResponseEvent) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> ChatResponseEvent:
    out: ChatResponseEvent = {}  # type: ignore[typeddict-item]
    return out
