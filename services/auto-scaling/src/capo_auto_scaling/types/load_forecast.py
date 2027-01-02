"""Generated from Smithy shape ``com.amazonaws.autoscaling#LoadForecast``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.predictive_scaling_forecast_timestamps
    import capo_auto_scaling.types.predictive_scaling_forecast_values
    import capo_auto_scaling.types.predictive_scaling_metric_specification


class LoadForecast(TypedDict, closed=True):
    timestamps: NotRequired[
        "capo_auto_scaling.types.predictive_scaling_forecast_timestamps.PredictiveScalingForecastTimestamps"
    ]
    """<p>The timestamps for the data points, in UTC format.</p>"""
    values: NotRequired[
        "capo_auto_scaling.types.predictive_scaling_forecast_values.PredictiveScalingForecastValues"
    ]
    """<p>The values of the data points.</p>"""
    metric_specification: NotRequired[
        "capo_auto_scaling.types.predictive_scaling_metric_specification.PredictiveScalingMetricSpecification"
    ]
    """<p>The metric specification for the load forecast.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadForecast:
    out: LoadForecast = {}  # type: ignore[typeddict-item]
    child_timestamps = el.find("Timestamps")
    if child_timestamps is not None:
        import capo_auto_scaling.types.predictive_scaling_forecast_timestamps

        out["timestamps"] = (
            capo_auto_scaling.types.predictive_scaling_forecast_timestamps._deserialize_query(
                child_timestamps
            )
        )
    child_values = el.find("Values")
    if child_values is not None:
        import capo_auto_scaling.types.predictive_scaling_forecast_values

        out["values"] = (
            capo_auto_scaling.types.predictive_scaling_forecast_values._deserialize_query(
                child_values
            )
        )
    child_metric_specification = el.find("MetricSpecification")
    if child_metric_specification is not None:
        import capo_auto_scaling.types.predictive_scaling_metric_specification

        out["metric_specification"] = (
            capo_auto_scaling.types.predictive_scaling_metric_specification._deserialize_query(
                child_metric_specification
            )
        )
    return out
