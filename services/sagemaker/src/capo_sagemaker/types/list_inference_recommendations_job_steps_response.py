"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceRecommendationsJobStepsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_recommendations_job_steps
    import capo_sagemaker.types.next_token


class ListInferenceRecommendationsJobStepsResponse(TypedDict, closed=True):
    steps: NotRequired[
        "capo_sagemaker.types.inference_recommendations_job_steps.InferenceRecommendationsJobSteps"
    ]
    """<p>A list of all subtask details in Inference Recommender.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token that you can specify in your next request to return more results from the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListInferenceRecommendationsJobStepsResponse:
    out: ListInferenceRecommendationsJobStepsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Steps") is not None:
        import capo_sagemaker.types.inference_recommendations_job_steps

        out["steps"] = (
            capo_sagemaker.types.inference_recommendations_job_steps._deserialize_aws_json_1_1(
                data["Steps"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
