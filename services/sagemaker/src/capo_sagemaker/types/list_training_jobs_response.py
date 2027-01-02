"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListTrainingJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.training_job_summaries


class ListTrainingJobsResponse(TypedDict, closed=True):
    training_job_summaries: NotRequired[
        "capo_sagemaker.types.training_job_summaries.TrainingJobSummaries"
    ]
    """<p>An array of <code>TrainingJobSummary</code> objects, each listing a training job.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of training jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTrainingJobsResponse:
    out: ListTrainingJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingJobSummaries") is not None:
        import capo_sagemaker.types.training_job_summaries

        out["training_job_summaries"] = (
            capo_sagemaker.types.training_job_summaries._deserialize_aws_json_1_1(
                data["TrainingJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
