"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIBenchmarkJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_benchmark_job_summary_list
    import capo_sagemaker.types.next_token


class ListAIBenchmarkJobsResponse(TypedDict, closed=True):
    ai_benchmark_jobs: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_summary_list.AIBenchmarkJobSummaryList"
    ]
    """<p>An array of <code>AIBenchmarkJobSummary</code> objects, one for each benchmark job that matches the specified filters.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAIBenchmarkJobsResponse:
    out: ListAIBenchmarkJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIBenchmarkJobs") is not None:
        import capo_sagemaker.types.ai_benchmark_job_summary_list

        out["ai_benchmark_jobs"] = (
            capo_sagemaker.types.ai_benchmark_job_summary_list._deserialize_aws_json_1_1(
                data["AIBenchmarkJobs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
