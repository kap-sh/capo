"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIRecommendationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_job_summary_list
    import capo_sagemaker.types.next_token


class ListAIRecommendationJobsResponse(TypedDict, closed=True):
    ai_recommendation_jobs: NotRequired[
        "capo_sagemaker.types.ai_recommendation_job_summary_list.AIRecommendationJobSummaryList"
    ]
    """<p>An array of <code>AIRecommendationJobSummary</code> objects, one for each recommendation job that matches the specified filters.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAIRecommendationJobsResponse:
    out: ListAIRecommendationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIRecommendationJobs") is not None:
        import capo_sagemaker.types.ai_recommendation_job_summary_list

        out["ai_recommendation_jobs"] = (
            capo_sagemaker.types.ai_recommendation_job_summary_list._deserialize_aws_json_1_1(
                data["AIRecommendationJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
