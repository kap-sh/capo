"""Generated from Smithy shape ``com.amazonaws.securityagent#ListCodeReviewJobsForCodeReviewOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_job_summary_list
    import capo_securityagent.types.next_token


class ListCodeReviewJobsForCodeReviewOutput(TypedDict, closed=True):
    code_review_job_summaries: NotRequired[
        "capo_securityagent.types.code_review_job_summary_list.CodeReviewJobSummaryList"
    ]
    """<p>The list of code review job summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCodeReviewJobsForCodeReviewOutput:
    out: ListCodeReviewJobsForCodeReviewOutput = {}  # type: ignore[typeddict-item]
    if data.get("codeReviewJobSummaries") is not None:
        import capo_securityagent.types.code_review_job_summary_list

        out["code_review_job_summaries"] = (
            capo_securityagent.types.code_review_job_summary_list._deserialize_json(
                data["codeReviewJobSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
