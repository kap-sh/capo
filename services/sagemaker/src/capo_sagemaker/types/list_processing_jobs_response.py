"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListProcessingJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.processing_job_summaries


class ListProcessingJobsResponse(TypedDict, closed=True):
    processing_job_summaries: NotRequired[
        "capo_sagemaker.types.processing_job_summaries.ProcessingJobSummaries"
    ]
    """<p>An array of <code>ProcessingJobSummary</code> objects, each listing a processing job.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of processing jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListProcessingJobsResponse:
    out: ListProcessingJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProcessingJobSummaries") is not None:
        import capo_sagemaker.types.processing_job_summaries

        out["processing_job_summaries"] = (
            capo_sagemaker.types.processing_job_summaries._deserialize_aws_json_1_1(
                data["ProcessingJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
