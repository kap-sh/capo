"""Generated from Smithy shape ``com.amazonaws.context#TraceDocument``."""

from typing import TypeAlias

"""<p>One raw trace document, up to 5 MiB (5,242,880 bytes) before encoding. Through the MCP server or another JSON client, send it as a base64-encoded string. If you use OpenTelemetry, split a large trace into multiple spans across <code>traceDocuments</code> and link them with your span metadata, instead of sending one oversized document.</p>"""
TraceDocument: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceDocument) -> TraceDocument:
    return value


def deserialize_cbor(data: TraceDocument) -> TraceDocument:
    return data
