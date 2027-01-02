"""Generated from Smithy shape ``com.amazonaws.xray#ListRetrievedTracesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.retrieval_status
    import capo_xray.types.string
    import capo_xray.types.trace_format_type
    import capo_xray.types.trace_span_list


class ListRetrievedTracesResult(TypedDict, closed=True):
    retrieval_status: NotRequired["capo_xray.types.retrieval_status.RetrievalStatus"]
    """<p> Status of the retrieval. </p>"""
    trace_format: NotRequired["capo_xray.types.trace_format_type.TraceFormatType"]
    """<p> Format of the requested traces. </p>"""
    traces: NotRequired["capo_xray.types.trace_span_list.TraceSpanList"]
    """<p> Full traces for the specified requests. </p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p> Specify the pagination token returned by a previous request to retrieve the next page of indexes. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRetrievedTracesResult:
    out: ListRetrievedTracesResult = {}  # type: ignore[typeddict-item]
    if data.get("RetrievalStatus") is not None:
        import capo_xray.types.retrieval_status

        out["retrieval_status"] = capo_xray.types.retrieval_status._deserialize_json(
            data["RetrievalStatus"]
        )
    if data.get("TraceFormat") is not None:
        import capo_xray.types.trace_format_type

        out["trace_format"] = capo_xray.types.trace_format_type._deserialize_json(
            data["TraceFormat"]
        )
    if data.get("Traces") is not None:
        import capo_xray.types.trace_span_list

        out["traces"] = capo_xray.types.trace_span_list._deserialize_json(
            data["Traces"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
