"""Generated from Smithy shape ``com.amazonaws.bedrock#ListEvaluationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_summaries
    import capo_bedrock.types.pagination_token


class ListEvaluationJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>Continuation token from the previous response, for Amazon Bedrock to list the next set of results.</p>"""
    job_summaries: NotRequired[
        "capo_bedrock.types.evaluation_summaries.EvaluationSummaries"
    ]
    """<p>A list of summaries of the evaluation jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEvaluationJobsResponse:
    out: ListEvaluationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("jobSummaries") is not None:
        import capo_bedrock.types.evaluation_summaries

        out["job_summaries"] = (
            capo_bedrock.types.evaluation_summaries._deserialize_json(
                data["jobSummaries"]
            )
        )
    return out
