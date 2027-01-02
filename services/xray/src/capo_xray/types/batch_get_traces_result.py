"""Generated from Smithy shape ``com.amazonaws.xray#BatchGetTracesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.string
    import capo_xray.types.trace_list
    import capo_xray.types.unprocessed_trace_id_list


class BatchGetTracesResult(TypedDict, closed=True):
    traces: NotRequired["capo_xray.types.trace_list.TraceList"]
    """<p>Full traces for the specified requests.</p>"""
    unprocessed_trace_ids: NotRequired[
        "capo_xray.types.unprocessed_trace_id_list.UnprocessedTraceIdList"
    ]
    """<p>Trace IDs of requests that haven't been processed.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetTracesResult:
    out: BatchGetTracesResult = {}  # type: ignore[typeddict-item]
    if data.get("Traces") is not None:
        import capo_xray.types.trace_list

        out["traces"] = capo_xray.types.trace_list._deserialize_json(data["Traces"])
    if data.get("UnprocessedTraceIds") is not None:
        import capo_xray.types.unprocessed_trace_id_list

        out["unprocessed_trace_ids"] = (
            capo_xray.types.unprocessed_trace_id_list._deserialize_json(
                data["UnprocessedTraceIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
