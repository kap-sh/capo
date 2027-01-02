"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#PredictiveScalingMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.predictive_scaling_metric_dimensions
    import capo_application_auto_scaling.types.predictive_scaling_metric_name
    import capo_application_auto_scaling.types.predictive_scaling_metric_namespace


class PredictiveScalingMetric(TypedDict, closed=True):
    dimensions: NotRequired[
        "capo_application_auto_scaling.types.predictive_scaling_metric_dimensions.PredictiveScalingMetricDimensions"
    ]
    """<p> Describes the dimensions of the metric. </p>"""
    metric_name: NotRequired[
        "capo_application_auto_scaling.types.predictive_scaling_metric_name.PredictiveScalingMetricName"
    ]
    """<p> The name of the metric. </p>"""
    namespace: NotRequired[
        "capo_application_auto_scaling.types.predictive_scaling_metric_namespace.PredictiveScalingMetricNamespace"
    ]
    """<p> The namespace of the metric. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PredictiveScalingMetric) -> dict:
    out: dict = {}
    if "dimensions" in value:
        import capo_application_auto_scaling.types.predictive_scaling_metric_dimensions

        out["Dimensions"] = (
            capo_application_auto_scaling.types.predictive_scaling_metric_dimensions._serialize_aws_json_1_1(
                value["dimensions"]
            )
        )
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> PredictiveScalingMetric:
    out: PredictiveScalingMetric = {}  # type: ignore[typeddict-item]
    if data.get("Dimensions") is not None:
        import capo_application_auto_scaling.types.predictive_scaling_metric_dimensions

        out["dimensions"] = (
            capo_application_auto_scaling.types.predictive_scaling_metric_dimensions._deserialize_aws_json_1_1(
                data["Dimensions"]
            )
        )
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    return out
