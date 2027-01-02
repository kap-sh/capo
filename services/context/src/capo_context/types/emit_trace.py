"""Generated from Smithy shape ``com.amazonaws.context#EmitTrace``."""

from typing import Literal, TypeAlias

EmitTrace: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EmitTrace) -> str:
    return value
