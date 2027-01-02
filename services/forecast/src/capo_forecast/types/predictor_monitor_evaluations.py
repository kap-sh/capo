"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorMonitorEvaluations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.predictor_monitor_evaluation

PredictorMonitorEvaluations: TypeAlias = list[
    "capo_forecast.types.predictor_monitor_evaluation.PredictorMonitorEvaluation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictorMonitorEvaluations:
    import capo_forecast.types.predictor_monitor_evaluation

    out: PredictorMonitorEvaluations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.predictor_monitor_evaluation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
