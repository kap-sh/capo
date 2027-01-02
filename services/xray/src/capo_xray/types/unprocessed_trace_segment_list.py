"""Generated from Smithy shape ``com.amazonaws.xray#UnprocessedTraceSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.unprocessed_trace_segment

UnprocessedTraceSegmentList: TypeAlias = list[
    "capo_xray.types.unprocessed_trace_segment.UnprocessedTraceSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedTraceSegmentList:
    import capo_xray.types.unprocessed_trace_segment

    out: UnprocessedTraceSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.unprocessed_trace_segment._deserialize_json(item))
    return out
