"""Generated from Smithy shape ``com.amazonaws.connect#GetMetricDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.historical_metric_results
    import capo_connect.types.next_token


class GetMetricDataResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p> <p>The token expires after 5 minutes from the time it is created. Subsequent requests that use the token must use the same request parameters as the request that generated the token.</p>"""
    metric_results: NotRequired[
        "capo_connect.types.historical_metric_results.HistoricalMetricResults"
    ]
    """<p>Information about the historical metrics.</p> <p>If no grouping is specified, a summary of metric data is returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetricDataResponse:
    out: GetMetricDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MetricResults") is not None:
        import capo_connect.types.historical_metric_results

        out["metric_results"] = (
            capo_connect.types.historical_metric_results._deserialize_json(
                data["MetricResults"]
            )
        )
    return out
