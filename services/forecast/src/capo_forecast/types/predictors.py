"""Generated from Smithy shape ``com.amazonaws.forecast#Predictors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.predictor_summary

Predictors: TypeAlias = list["capo_forecast.types.predictor_summary.PredictorSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Predictors:
    import capo_forecast.types.predictor_summary

    out: Predictors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.predictor_summary._deserialize_aws_json_1_1(item)
        )
    return out
