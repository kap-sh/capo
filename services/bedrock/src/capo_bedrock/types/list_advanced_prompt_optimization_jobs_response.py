"""Generated from Smithy shape ``com.amazonaws.bedrock#ListAdvancedPromptOptimizationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.advanced_prompt_optimization_job_summaries
    import capo_bedrock.types.pagination_token


class ListAdvancedPromptOptimizationJobsResponse(TypedDict, closed=True):
    job_summaries: NotRequired[
        "capo_bedrock.types.advanced_prompt_optimization_job_summaries.AdvancedPromptOptimizationJobSummaries"
    ]
    """<p>A list of advanced prompt optimization job summaries.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, use this token in a subsequent request to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAdvancedPromptOptimizationJobsResponse:
    out: ListAdvancedPromptOptimizationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobSummaries") is not None:
        import capo_bedrock.types.advanced_prompt_optimization_job_summaries

        out["job_summaries"] = (
            capo_bedrock.types.advanced_prompt_optimization_job_summaries._deserialize_json(
                data["jobSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
