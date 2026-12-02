"""Generated from Smithy shape ``com.amazonaws.context#TraceFormat``."""

from typing import Literal, TypeAlias, cast

"""<p>The trace schema of the documents in a PutTrace request.</p>"""
TraceFormat: TypeAlias = Literal[
    "OTEL",
    "ANTHROPIC",
    "BEDROCK_CONVERSE",
    "KIRO",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceFormat) -> str:
    return value


def deserialize_cbor(data: str) -> TraceFormat:
    return cast(TraceFormat, data)
