"""Generated from Smithy shape ``com.amazonaws.sagemaker#RealTimeInferenceRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.real_time_inference_recommendation

RealTimeInferenceRecommendations: TypeAlias = list[
    "capo_sagemaker.types.real_time_inference_recommendation.RealTimeInferenceRecommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RealTimeInferenceRecommendations:
    import capo_sagemaker.types.real_time_inference_recommendation

    out: RealTimeInferenceRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.real_time_inference_recommendation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
