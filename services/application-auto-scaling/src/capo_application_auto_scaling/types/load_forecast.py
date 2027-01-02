"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#LoadForecast``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_application_auto_scaling.errors import DeserializationError

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.predictive_scaling_forecast_timestamps
    import capo_application_auto_scaling.types.predictive_scaling_forecast_values
    import capo_application_auto_scaling.types.predictive_scaling_metric_specification


class LoadForecast(TypedDict, closed=True):
    timestamps: "capo_application_auto_scaling.types.predictive_scaling_forecast_timestamps.PredictiveScalingForecastTimestamps"
    """<p> The timestamps for the data points, in UTC format. </p>"""
    values: "capo_application_auto_scaling.types.predictive_scaling_forecast_values.PredictiveScalingForecastValues"
    """<p> The values of the data points. </p>"""
    metric_specification: "capo_application_auto_scaling.types.predictive_scaling_metric_specification.PredictiveScalingMetricSpecification"
    """<p> The metric specification for the load forecast. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LoadForecast:
    out: LoadForecast = {}  # type: ignore[typeddict-item]
    if data.get("Timestamps") is not None:
        import capo_application_auto_scaling.types.predictive_scaling_forecast_timestamps

        out["timestamps"] = (
            capo_application_auto_scaling.types.predictive_scaling_forecast_timestamps._deserialize_aws_json_1_1(
                data["Timestamps"]
            )
        )
    else:
        out["timestamps"] = []
    if data.get("Values") is not None:
        import capo_application_auto_scaling.types.predictive_scaling_forecast_values

        out["values"] = (
            capo_application_auto_scaling.types.predictive_scaling_forecast_values._deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    if data.get("MetricSpecification") is not None:
        import capo_application_auto_scaling.types.predictive_scaling_metric_specification

        out["metric_specification"] = (
            capo_application_auto_scaling.types.predictive_scaling_metric_specification._deserialize_aws_json_1_1(
                data["MetricSpecification"]
            )
        )
    else:
        raise DeserializationError("LoadForecast.metric_specification required")
    return out
