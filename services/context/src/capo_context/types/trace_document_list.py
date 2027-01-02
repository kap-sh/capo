"""Generated from Smithy shape ``com.amazonaws.context#TraceDocumentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.trace_document

TraceDocumentList: TypeAlias = list["capo_context.types.trace_document.TraceDocument"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraceDocumentList) -> list:
    import capo_context.types.trace_document

    out: list = []
    for item in value:
        out.append(capo_context.types.trace_document._serialize_cbor(item))
    return out


def _redact_sensitive(value: TraceDocumentList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
