"""Generated from Smithy shape ``com.amazonaws.connect#GetMetricDataV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.metric_results_v2
    import capo_connect.types.next_token2500


class GetMetricDataV2Response(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    metric_results: NotRequired["capo_connect.types.metric_results_v2.MetricResultsV2"]
    """<p>Information about the metrics requested in the API request If no grouping is specified, a summary of metric data is returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetricDataV2Response:
    out: GetMetricDataV2Response = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MetricResults") is not None:
        import capo_connect.types.metric_results_v2

        out["metric_results"] = capo_connect.types.metric_results_v2._deserialize_json(
            data["MetricResults"]
        )
    return out
