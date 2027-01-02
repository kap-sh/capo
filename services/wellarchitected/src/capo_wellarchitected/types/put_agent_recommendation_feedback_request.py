"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PutAgentRecommendationFeedbackRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.agent_recommendation_arn
    import capo_wellarchitected.types.feedback_category
    import capo_wellarchitected.types.recommendation_feedback_type
    import capo_wellarchitected.types.sensitive_string


class PutAgentRecommendationFeedbackRequest(TypedDict, closed=True):
    recommendation_arn: (
        "capo_wellarchitected.types.agent_recommendation_arn.AgentRecommendationArn"
    )
    """<p>The Amazon Resource Name (ARN) of the recommendation to provide feedback for.</p>"""
    type: "capo_wellarchitected.types.recommendation_feedback_type.RecommendationFeedbackType"
    """<p>The type of feedback being provided.</p>"""
    feedback_category: NotRequired[
        "capo_wellarchitected.types.feedback_category.FeedbackCategory"
    ]
    """<p>Optional category classifying the nature of the feedback.</p>"""
    comments: NotRequired["capo_wellarchitected.types.sensitive_string.SensitiveString"]
    """<p>Optional comments providing additional context about the feedback.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAgentRecommendationFeedbackRequest) -> dict:
    out: dict = {}
    import capo_wellarchitected.types.recommendation_feedback_type

    out["type"] = (
        capo_wellarchitected.types.recommendation_feedback_type._serialize_json(
            value["type"]
        )
    )
    if "feedback_category" in value:
        import capo_wellarchitected.types.feedback_category

        out["feedbackCategory"] = (
            capo_wellarchitected.types.feedback_category._serialize_json(
                value["feedback_category"]
            )
        )
    if "comments" in value:
        out["comments"] = value["comments"]
    return out


def _redact_sensitive(value: PutAgentRecommendationFeedbackRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comments" in value:
        out["comments"] = "*** Sensitive Data Redacted ***"
    return out
