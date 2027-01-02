"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAutoMLJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_summaries
    import capo_sagemaker.types.next_token


class ListAutoMLJobsResponse(TypedDict, closed=True):
    auto_ml_job_summaries: NotRequired[
        "capo_sagemaker.types.auto_ml_job_summaries.AutoMLJobSummaries"
    ]
    """<p>Returns a summary list of jobs.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAutoMLJobsResponse:
    out: ListAutoMLJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AutoMLJobSummaries") is not None:
        import capo_sagemaker.types.auto_ml_job_summaries

        out["auto_ml_job_summaries"] = (
            capo_sagemaker.types.auto_ml_job_summaries._deserialize_aws_json_1_1(
                data["AutoMLJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
