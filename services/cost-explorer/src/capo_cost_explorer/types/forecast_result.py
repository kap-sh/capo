"""Generated from Smithy shape ``com.amazonaws.costexplorer#ForecastResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.generic_string


class ForecastResult(TypedDict, closed=True):
    time_period: NotRequired["capo_cost_explorer.types.date_interval.DateInterval"]
    """<p>The period of time that the forecast covers.</p>"""
    mean_value: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The mean value of the forecast.</p>"""
    prediction_interval_lower_bound: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The lower limit for the prediction interval. </p>"""
    prediction_interval_upper_bound: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The upper limit for the prediction interval. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ForecastResult:
    out: ForecastResult = {}  # type: ignore[typeddict-item]
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval._deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    if data.get("MeanValue") is not None:
        out["mean_value"] = data["MeanValue"]
    if data.get("PredictionIntervalLowerBound") is not None:
        out["prediction_interval_lower_bound"] = data["PredictionIntervalLowerBound"]
    if data.get("PredictionIntervalUpperBound") is not None:
        out["prediction_interval_upper_bound"] = data["PredictionIntervalUpperBound"]
    return out
