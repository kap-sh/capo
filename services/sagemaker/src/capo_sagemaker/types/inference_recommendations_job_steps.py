"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceRecommendationsJobSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_recommendations_job_step

InferenceRecommendationsJobSteps: TypeAlias = list[
    "capo_sagemaker.types.inference_recommendations_job_step.InferenceRecommendationsJobStep"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceRecommendationsJobSteps:
    import capo_sagemaker.types.inference_recommendations_job_step

    out: InferenceRecommendationsJobSteps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_recommendations_job_step._deserialize_aws_json_1_1(
                item
            )
        )
    return out
