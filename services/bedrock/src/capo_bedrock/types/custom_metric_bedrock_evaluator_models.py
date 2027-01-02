"""Generated from Smithy shape ``com.amazonaws.bedrock#CustomMetricBedrockEvaluatorModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.custom_metric_bedrock_evaluator_model

CustomMetricBedrockEvaluatorModels: TypeAlias = list[
    "capo_bedrock.types.custom_metric_bedrock_evaluator_model.CustomMetricBedrockEvaluatorModel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomMetricBedrockEvaluatorModels) -> list:
    import capo_bedrock.types.custom_metric_bedrock_evaluator_model

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.custom_metric_bedrock_evaluator_model._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> CustomMetricBedrockEvaluatorModels:
    import capo_bedrock.types.custom_metric_bedrock_evaluator_model

    out: CustomMetricBedrockEvaluatorModels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.custom_metric_bedrock_evaluator_model._deserialize_json(
                item
            )
        )
    return out
