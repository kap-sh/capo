"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#ListCodeReviewsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.code_review_summaries
    import capo_codeguru_reviewer.types.next_token


class ListCodeReviewsResponse(TypedDict, closed=True):
    code_review_summaries: NotRequired[
        "capo_codeguru_reviewer.types.code_review_summaries.CodeReviewSummaries"
    ]
    """<p>A list of code reviews that meet the criteria of the request.</p>"""
    next_token: NotRequired["capo_codeguru_reviewer.types.next_token.NextToken"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCodeReviewsResponse:
    out: ListCodeReviewsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeReviewSummaries") is not None:
        import capo_codeguru_reviewer.types.code_review_summaries

        out["code_review_summaries"] = (
            capo_codeguru_reviewer.types.code_review_summaries._deserialize_json(
                data["CodeReviewSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
