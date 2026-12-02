"""Generated from Smithy shape ``com.amazonaws.context#EmitTrace``."""

from typing import Literal, TypeAlias, cast

EmitTrace: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EmitTrace) -> str:
    return value


def deserialize_cbor(data: str) -> EmitTrace:
    return cast(EmitTrace, data)
