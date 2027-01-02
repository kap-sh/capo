"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.ai_recommendation_job_arn
    import capo_sagemaker.types.ai_recommendation_job_status
    import capo_sagemaker.types.timestamp


class AIRecommendationJobSummary(TypedDict, closed=True):
    ai_recommendation_job_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the recommendation job.</p>"""
    ai_recommendation_job_arn: NotRequired[
        "capo_sagemaker.types.ai_recommendation_job_arn.AIRecommendationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the recommendation job.</p>"""
    ai_recommendation_job_status: NotRequired[
        "capo_sagemaker.types.ai_recommendation_job_status.AIRecommendationJobStatus"
    ]
    """<p>The status of the recommendation job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the recommendation job was created.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the recommendation job completed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationJobSummary:
    out: AIRecommendationJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("AIRecommendationJobName") is not None:
        out["ai_recommendation_job_name"] = data["AIRecommendationJobName"]
    if data.get("AIRecommendationJobArn") is not None:
        out["ai_recommendation_job_arn"] = data["AIRecommendationJobArn"]
    if data.get("AIRecommendationJobStatus") is not None:
        import capo_sagemaker.types.ai_recommendation_job_status

        out["ai_recommendation_job_status"] = (
            capo_sagemaker.types.ai_recommendation_job_status._deserialize_aws_json_1_1(
                data["AIRecommendationJobStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
