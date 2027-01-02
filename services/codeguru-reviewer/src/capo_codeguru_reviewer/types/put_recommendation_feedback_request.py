"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#PutRecommendationFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.arn
    import capo_codeguru_reviewer.types.reactions
    import capo_codeguru_reviewer.types.recommendation_id


class PutRecommendationFeedbackRequest(TypedDict, closed=True):
    code_review_arn: "capo_codeguru_reviewer.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the <a href="https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html">CodeReview</a> object. </p>"""
    recommendation_id: "capo_codeguru_reviewer.types.recommendation_id.RecommendationId"
    """<p>The recommendation ID that can be used to track the provided recommendations and then to collect the feedback.</p>"""
    reactions: "capo_codeguru_reviewer.types.reactions.Reactions"
    """<p>List for storing reactions. Reactions are utf-8 text code for emojis. If you send an empty list it clears all your feedback.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutRecommendationFeedbackRequest) -> dict:
    out: dict = {}
    out["CodeReviewArn"] = value["code_review_arn"]
    out["RecommendationId"] = value["recommendation_id"]
    import capo_codeguru_reviewer.types.reactions

    out["Reactions"] = capo_codeguru_reviewer.types.reactions._serialize_json(
        value["reactions"]
    )
    return out
