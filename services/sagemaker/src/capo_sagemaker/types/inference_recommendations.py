"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_recommendation

InferenceRecommendations: TypeAlias = list[
    "capo_sagemaker.types.inference_recommendation.InferenceRecommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceRecommendations:
    import capo_sagemaker.types.inference_recommendation

    out: InferenceRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_recommendation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
