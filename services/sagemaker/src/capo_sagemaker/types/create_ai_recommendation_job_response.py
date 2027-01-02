"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateAIRecommendationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_job_arn


class CreateAIRecommendationJobResponse(TypedDict, closed=True):
    ai_recommendation_job_arn: NotRequired[
        "capo_sagemaker.types.ai_recommendation_job_arn.AIRecommendationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the created recommendation job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateAIRecommendationJobResponse:
    out: CreateAIRecommendationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIRecommendationJobArn") is not None:
        out["ai_recommendation_job_arn"] = data["AIRecommendationJobArn"]
    return out
