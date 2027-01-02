"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceRecommendationsJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_recommendations_jobs
    import capo_sagemaker.types.next_token


class ListInferenceRecommendationsJobsResponse(TypedDict, closed=True):
    inference_recommendations_jobs: NotRequired[
        "capo_sagemaker.types.inference_recommendations_jobs.InferenceRecommendationsJobs"
    ]
    """<p>The recommendations created from the Amazon SageMaker Inference Recommender job.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of recommendations, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInferenceRecommendationsJobsResponse:
    out: ListInferenceRecommendationsJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InferenceRecommendationsJobs") is not None:
        import capo_sagemaker.types.inference_recommendations_jobs

        out["inference_recommendations_jobs"] = (
            capo_sagemaker.types.inference_recommendations_jobs._deserialize_aws_json_1_1(
                data["InferenceRecommendationsJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
