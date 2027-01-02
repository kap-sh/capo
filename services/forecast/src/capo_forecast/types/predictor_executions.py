"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorExecutions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.predictor_execution

PredictorExecutions: TypeAlias = list[
    "capo_forecast.types.predictor_execution.PredictorExecution"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictorExecutions:
    import capo_forecast.types.predictor_execution

    out: PredictorExecutions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.predictor_execution._deserialize_aws_json_1_1(item)
        )
    return out
