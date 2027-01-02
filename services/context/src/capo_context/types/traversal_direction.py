"""Generated from Smithy shape ``com.amazonaws.context#TraversalDirection``."""

from typing import Literal, TypeAlias

TraversalDirection: TypeAlias = Literal[
    "OUTGOING",
    "INCOMING",
    "BOTH",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraversalDirection) -> str:
    return value
