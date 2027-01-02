"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetCostForecastResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.forecast_results_by_time
    import capo_cost_explorer.types.metric_value


class GetCostForecastResponse(TypedDict, closed=True):
    total: NotRequired["capo_cost_explorer.types.metric_value.MetricValue"]
    """<p>How much you are forecasted to spend over the forecast period, in <code>USD</code>.</p>"""
    forecast_results_by_time: NotRequired[
        "capo_cost_explorer.types.forecast_results_by_time.ForecastResultsByTime"
    ]
    """<p>The forecasts for your query, in order. For <code>DAILY</code> forecasts, this is a list of days. For <code>MONTHLY</code> forecasts, this is a list of months.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCostForecastResponse:
    out: GetCostForecastResponse = {}  # type: ignore[typeddict-item]
    if data.get("Total") is not None:
        import capo_cost_explorer.types.metric_value

        out["total"] = capo_cost_explorer.types.metric_value._deserialize_aws_json_1_1(
            data["Total"]
        )
    if data.get("ForecastResultsByTime") is not None:
        import capo_cost_explorer.types.forecast_results_by_time

        out["forecast_results_by_time"] = (
            capo_cost_explorer.types.forecast_results_by_time._deserialize_aws_json_1_1(
                data["ForecastResultsByTime"]
            )
        )
    return out
