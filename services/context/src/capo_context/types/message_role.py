"""Generated from Smithy shape ``com.amazonaws.context#MessageRole``."""

from typing import Literal, TypeAlias, cast

MessageRole: TypeAlias = Literal[
    "USER",
    "ASSISTANT",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MessageRole) -> str:
    return value


def deserialize_cbor(data: str) -> MessageRole:
    return cast(MessageRole, data)
