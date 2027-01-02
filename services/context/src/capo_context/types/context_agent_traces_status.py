"""Generated from Smithy shape ``com.amazonaws.context#ContextAgentTracesStatus``."""

from typing import Literal, TypeAlias, cast

ContextAgentTracesStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContextAgentTracesStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> ContextAgentTracesStatus:
    return cast(ContextAgentTracesStatus, data)
