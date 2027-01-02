"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.summary_metric_query_results


class GetMetricsResponse(TypedDict, closed=True):
    summary_metric_query_results: NotRequired[
        "capo_iot_wireless.types.summary_metric_query_results.SummaryMetricQueryResults"
    ]
    """<p>The list of summary metrics that were retrieved.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetricsResponse:
    out: GetMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SummaryMetricQueryResults") is not None:
        import capo_iot_wireless.types.summary_metric_query_results

        out["summary_metric_query_results"] = (
            capo_iot_wireless.types.summary_metric_query_results._deserialize_json(
                data["SummaryMetricQueryResults"]
            )
        )
    return out
