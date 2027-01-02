"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorEvaluationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.evaluation_result

PredictorEvaluationResults: TypeAlias = list[
    "capo_forecast.types.evaluation_result.EvaluationResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictorEvaluationResults:
    import capo_forecast.types.evaluation_result

    out: PredictorEvaluationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.evaluation_result._deserialize_aws_json_1_1(item)
        )
    return out
