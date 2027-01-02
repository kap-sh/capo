"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationReviewRequestComment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.evaluation_review_request_comment_content
    import capo_connect.types.timestamp


class EvaluationReviewRequestComment(TypedDict, closed=True):
    comment: NotRequired[
        "capo_connect.types.evaluation_review_request_comment_content.EvaluationReviewRequestCommentContent"
    ]
    """<p>The text content of the review request comment.</p>"""
    created_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the evaluation review request comment was created.</p>"""
    created_by: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The user who created the evaluation review request comment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationReviewRequestComment:
    out: EvaluationReviewRequestComment = {}  # type: ignore[typeddict-item]
    if data.get("Comment") is not None:
        out["comment"] = data["Comment"]
    if data.get("CreatedTime") is not None:
        import capo_connect.types.timestamp

        out["created_time"] = capo_connect.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    return out
