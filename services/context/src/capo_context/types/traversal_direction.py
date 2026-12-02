"""Generated from Smithy shape ``com.amazonaws.context#TraversalDirection``."""

from typing import Literal, TypeAlias, cast

TraversalDirection: TypeAlias = Literal[
    "OUTGOING",
    "INCOMING",
    "BOTH",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraversalDirection) -> str:
    return value


def deserialize_cbor(data: str) -> TraversalDirection:
    return cast(TraversalDirection, data)
