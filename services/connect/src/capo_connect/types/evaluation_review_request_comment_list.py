"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationReviewRequestCommentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_review_request_comment

EvaluationReviewRequestCommentList: TypeAlias = list[
    "capo_connect.types.evaluation_review_request_comment.EvaluationReviewRequestComment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationReviewRequestCommentList:
    import capo_connect.types.evaluation_review_request_comment

    out: EvaluationReviewRequestCommentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_review_request_comment._deserialize_json(item)
        )
    return out
