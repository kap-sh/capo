"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#ListRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.next_token
    import capo_codeguru_reviewer.types.recommendation_summaries


class ListRecommendationsResponse(TypedDict, closed=True):
    recommendation_summaries: NotRequired[
        "capo_codeguru_reviewer.types.recommendation_summaries.RecommendationSummaries"
    ]
    """<p>List of recommendations for the requested code review.</p>"""
    next_token: NotRequired["capo_codeguru_reviewer.types.next_token.NextToken"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommendationsResponse:
    out: ListRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationSummaries") is not None:
        import capo_codeguru_reviewer.types.recommendation_summaries

        out["recommendation_summaries"] = (
            capo_codeguru_reviewer.types.recommendation_summaries._deserialize_json(
                data["RecommendationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
