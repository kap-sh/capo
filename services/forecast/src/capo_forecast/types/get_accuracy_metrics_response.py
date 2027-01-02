"""Generated from Smithy shape ``com.amazonaws.forecast#GetAccuracyMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.auto_ml_override_strategy
    import capo_forecast.types.boolean
    import capo_forecast.types.optimization_metric
    import capo_forecast.types.predictor_evaluation_results


class GetAccuracyMetricsResponse(TypedDict, closed=True):
    predictor_evaluation_results: NotRequired[
        "capo_forecast.types.predictor_evaluation_results.PredictorEvaluationResults"
    ]
    """<p>An array of results from evaluating the predictor.</p>"""
    is_auto_predictor: NotRequired["capo_forecast.types.boolean.Boolean"]
    """<p>Whether the predictor was created with <a>CreateAutoPredictor</a>.</p>"""
    auto_ml_override_strategy: NotRequired[
        "capo_forecast.types.auto_ml_override_strategy.AutoMLOverrideStrategy"
    ]
    """<note> <p> The <code>LatencyOptimized</code> AutoML override strategy is only available in private beta. Contact Amazon Web Services Support or your account manager to learn more about access privileges. </p> </note> <p>The AutoML strategy used to train the predictor. Unless <code>LatencyOptimized</code> is specified, the AutoML strategy optimizes predictor accuracy.</p> <p>This parameter is only valid for predictors trained using AutoML.</p>"""
    optimization_metric: NotRequired[
        "capo_forecast.types.optimization_metric.OptimizationMetric"
    ]
    """<p>The accuracy metric used to optimize the predictor.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAccuracyMetricsResponse:
    out: GetAccuracyMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PredictorEvaluationResults") is not None:
        import capo_forecast.types.predictor_evaluation_results

        out["predictor_evaluation_results"] = (
            capo_forecast.types.predictor_evaluation_results._deserialize_aws_json_1_1(
                data["PredictorEvaluationResults"]
            )
        )
    if data.get("IsAutoPredictor") is not None:
        out["is_auto_predictor"] = data["IsAutoPredictor"]
    if data.get("AutoMLOverrideStrategy") is not None:
        import capo_forecast.types.auto_ml_override_strategy

        out["auto_ml_override_strategy"] = (
            capo_forecast.types.auto_ml_override_strategy._deserialize_aws_json_1_1(
                data["AutoMLOverrideStrategy"]
            )
        )
    if data.get("OptimizationMetric") is not None:
        import capo_forecast.types.optimization_metric

        out["optimization_metric"] = (
            capo_forecast.types.optimization_metric._deserialize_aws_json_1_1(
                data["OptimizationMetric"]
            )
        )
    return out
