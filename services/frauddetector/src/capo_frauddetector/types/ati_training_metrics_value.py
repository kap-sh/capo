"""Generated from Smithy shape ``com.amazonaws.frauddetector#ATITrainingMetricsValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.ati_metric_data_points_list
    import capo_frauddetector.types.ati_model_performance


class ATITrainingMetricsValue(TypedDict, closed=True):
    metric_data_points: NotRequired[
        "capo_frauddetector.types.ati_metric_data_points_list.ATIMetricDataPointsList"
    ]
    """<p> The model's performance metrics data points. </p>"""
    model_performance: NotRequired[
        "capo_frauddetector.types.ati_model_performance.ATIModelPerformance"
    ]
    """<p> The model's overall performance scores. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ATITrainingMetricsValue:
    out: ATITrainingMetricsValue = {}  # type: ignore[typeddict-item]
    if data.get("metricDataPoints") is not None:
        import capo_frauddetector.types.ati_metric_data_points_list

        out["metric_data_points"] = (
            capo_frauddetector.types.ati_metric_data_points_list._deserialize_aws_json_1_1(
                data["metricDataPoints"]
            )
        )
    if data.get("modelPerformance") is not None:
        import capo_frauddetector.types.ati_model_performance

        out["model_performance"] = (
            capo_frauddetector.types.ati_model_performance._deserialize_aws_json_1_1(
                data["modelPerformance"]
            )
        )
    return out
