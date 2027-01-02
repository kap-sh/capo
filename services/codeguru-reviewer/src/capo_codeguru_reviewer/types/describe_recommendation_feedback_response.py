"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#DescribeRecommendationFeedbackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.recommendation_feedback


class DescribeRecommendationFeedbackResponse(TypedDict, closed=True):
    recommendation_feedback: NotRequired[
        "capo_codeguru_reviewer.types.recommendation_feedback.RecommendationFeedback"
    ]
    """<p>The recommendation feedback given by the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRecommendationFeedbackResponse:
    out: DescribeRecommendationFeedbackResponse = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationFeedback") is not None:
        import capo_codeguru_reviewer.types.recommendation_feedback

        out["recommendation_feedback"] = (
            capo_codeguru_reviewer.types.recommendation_feedback._deserialize_json(
                data["RecommendationFeedback"]
            )
        )
    return out
