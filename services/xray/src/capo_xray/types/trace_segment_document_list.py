"""Generated from Smithy shape ``com.amazonaws.xray#TraceSegmentDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.trace_segment_document

TraceSegmentDocumentList: TypeAlias = list[
    "capo_xray.types.trace_segment_document.TraceSegmentDocument"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TraceSegmentDocumentList) -> list:
    return list(value)
