"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeName``."""

from typing import Literal, TypeAlias, cast

"""A span attribute that trace stats report."""
TraceAttributeName: TypeAlias = Literal[
    "MODEL",
    "TOOL_NAME",
    "SYSTEM_INSTRUCTIONS",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceAttributeName) -> str:
    return value


def deserialize_cbor(data: str) -> TraceAttributeName:
    return cast(TraceAttributeName, data)
