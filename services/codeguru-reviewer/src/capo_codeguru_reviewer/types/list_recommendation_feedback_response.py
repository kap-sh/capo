"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#ListRecommendationFeedbackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.next_token
    import capo_codeguru_reviewer.types.recommendation_feedback_summaries


class ListRecommendationFeedbackResponse(TypedDict, closed=True):
    recommendation_feedback_summaries: NotRequired[
        "capo_codeguru_reviewer.types.recommendation_feedback_summaries.RecommendationFeedbackSummaries"
    ]
    """<p>Recommendation feedback summaries corresponding to the code review ARN.</p>"""
    next_token: NotRequired["capo_codeguru_reviewer.types.next_token.NextToken"]
    """<p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommendationFeedbackResponse:
    out: ListRecommendationFeedbackResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationFeedbackSummaries") is not None:
        import capo_codeguru_reviewer.types.recommendation_feedback_summaries

        out["recommendation_feedback_summaries"] = (
            capo_codeguru_reviewer.types.recommendation_feedback_summaries._deserialize_json(
                data["RecommendationFeedbackSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
