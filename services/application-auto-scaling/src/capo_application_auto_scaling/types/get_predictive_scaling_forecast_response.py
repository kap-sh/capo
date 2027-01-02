"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#GetPredictiveScalingForecastResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.capacity_forecast
    import capo_application_auto_scaling.types.load_forecasts
    import capo_application_auto_scaling.types.timestamp_type


class GetPredictiveScalingForecastResponse(TypedDict, closed=True):
    load_forecast: NotRequired[
        "capo_application_auto_scaling.types.load_forecasts.LoadForecasts"
    ]
    """<p> The load forecast. </p>"""
    capacity_forecast: NotRequired[
        "capo_application_auto_scaling.types.capacity_forecast.CapacityForecast"
    ]
    """<p> The capacity forecast. </p>"""
    update_time: NotRequired[
        "capo_application_auto_scaling.types.timestamp_type.TimestampType"
    ]
    """<p> The time the forecast was made. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPredictiveScalingForecastResponse:
    out: GetPredictiveScalingForecastResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoadForecast") is not None:
        import capo_application_auto_scaling.types.load_forecasts

        out["load_forecast"] = (
            capo_application_auto_scaling.types.load_forecasts._deserialize_aws_json_1_1(
                data["LoadForecast"]
            )
        )
    if data.get("CapacityForecast") is not None:
        import capo_application_auto_scaling.types.capacity_forecast

        out["capacity_forecast"] = (
            capo_application_auto_scaling.types.capacity_forecast._deserialize_aws_json_1_1(
                data["CapacityForecast"]
            )
        )
    if data.get("UpdateTime") is not None:
        import capo_application_auto_scaling.types.timestamp_type

        out["update_time"] = (
            capo_application_auto_scaling.types.timestamp_type._deserialize_aws_json_1_1(
                data["UpdateTime"]
            )
        )
    return out
