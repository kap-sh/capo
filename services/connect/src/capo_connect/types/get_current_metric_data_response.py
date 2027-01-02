"""Generated from Smithy shape ``com.amazonaws.connect#GetCurrentMetricDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.current_metric_results
    import capo_connect.types.next_token
    import capo_connect.types.timestamp


class GetCurrentMetricDataResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p> <p>The token expires after 5 minutes from the time it is created. Subsequent requests that use the token must use the same request parameters as the request that generated the token.</p>"""
    metric_results: NotRequired[
        "capo_connect.types.current_metric_results.CurrentMetricResults"
    ]
    """<p>Information about the real-time metrics.</p>"""
    data_snapshot_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The time at which the metrics were retrieved and cached for pagination.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total count of the result, regardless of the current page size. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCurrentMetricDataResponse:
    out: GetCurrentMetricDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MetricResults") is not None:
        import capo_connect.types.current_metric_results

        out["metric_results"] = (
            capo_connect.types.current_metric_results._deserialize_json(
                data["MetricResults"]
            )
        )
    if data.get("DataSnapshotTime") is not None:
        import capo_connect.types.timestamp

        out["data_snapshot_time"] = capo_connect.types.timestamp._deserialize_json(
            data["DataSnapshotTime"]
        )
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
