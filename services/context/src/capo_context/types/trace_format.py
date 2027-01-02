"""Generated from Smithy shape ``com.amazonaws.context#TraceFormat``."""

from typing import Literal, TypeAlias

"""<p>The trace schema of the documents in a PutTrace request.</p>"""
TraceFormat: TypeAlias = Literal[
    "OTEL",
    "ANTHROPIC",
    "BEDROCK_CONVERSE",
    "KIRO",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraceFormat) -> str:
    return value
