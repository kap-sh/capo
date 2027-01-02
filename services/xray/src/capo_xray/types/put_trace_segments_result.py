"""Generated from Smithy shape ``com.amazonaws.xray#PutTraceSegmentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.unprocessed_trace_segment_list


class PutTraceSegmentsResult(TypedDict, closed=True):
    unprocessed_trace_segments: NotRequired[
        "capo_xray.types.unprocessed_trace_segment_list.UnprocessedTraceSegmentList"
    ]
    """<p>Segments that failed processing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutTraceSegmentsResult:
    out: PutTraceSegmentsResult = {}  # type: ignore[typeddict-item]
    if data.get("UnprocessedTraceSegments") is not None:
        import capo_xray.types.unprocessed_trace_segment_list

        out["unprocessed_trace_segments"] = (
            capo_xray.types.unprocessed_trace_segment_list._deserialize_json(
                data["UnprocessedTraceSegments"]
            )
        )
    return out
