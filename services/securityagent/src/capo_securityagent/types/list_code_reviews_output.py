"""Generated from Smithy shape ``com.amazonaws.securityagent#ListCodeReviewsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.code_review_summary_list
    import capo_securityagent.types.next_token


class ListCodeReviewsOutput(TypedDict, closed=True):
    code_review_summaries: NotRequired[
        "capo_securityagent.types.code_review_summary_list.CodeReviewSummaryList"
    ]
    """<p>The list of code review summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCodeReviewsOutput:
    out: ListCodeReviewsOutput = {}  # type: ignore[typeddict-item]
    if data.get("codeReviewSummaries") is not None:
        import capo_securityagent.types.code_review_summary_list

        out["code_review_summaries"] = (
            capo_securityagent.types.code_review_summary_list._deserialize_json(
                data["codeReviewSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
