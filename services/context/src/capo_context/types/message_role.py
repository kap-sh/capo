"""Generated from Smithy shape ``com.amazonaws.context#MessageRole``."""

from typing import Literal, TypeAlias

MessageRole: TypeAlias = Literal[
    "USER",
    "ASSISTANT",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MessageRole) -> str:
    return value
