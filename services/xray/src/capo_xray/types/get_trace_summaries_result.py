"""Generated from Smithy shape ``com.amazonaws.xray#GetTraceSummariesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_long
    import capo_xray.types.string
    import capo_xray.types.timestamp
    import capo_xray.types.trace_summary_list


class GetTraceSummariesResult(TypedDict, closed=True):
    trace_summaries: NotRequired["capo_xray.types.trace_summary_list.TraceSummaryList"]
    """<p>Trace IDs and annotations for traces that were found in the specified time frame.</p>"""
    approximate_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The start time of this page of results.</p>"""
    traces_processed_count: NotRequired["capo_xray.types.nullable_long.NullableLong"]
    """<p>The total number of traces processed, including traces that did not match the specified filter expression.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>If the requested time frame contained more than one page of results, you can use this token to retrieve the next page. The first page contains the most recent results, closest to the end of the time frame.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTraceSummariesResult:
    out: GetTraceSummariesResult = {}  # type: ignore[typeddict-item]
    if data.get("TraceSummaries") is not None:
        import capo_xray.types.trace_summary_list

        out["trace_summaries"] = capo_xray.types.trace_summary_list._deserialize_json(
            data["TraceSummaries"]
        )
    if data.get("ApproximateTime") is not None:
        import capo_xray.types.timestamp

        out["approximate_time"] = capo_xray.types.timestamp._deserialize_json(
            data["ApproximateTime"]
        )
    if data.get("TracesProcessedCount") is not None:
        out["traces_processed_count"] = data["TracesProcessedCount"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
