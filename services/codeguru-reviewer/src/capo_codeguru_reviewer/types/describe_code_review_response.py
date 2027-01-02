"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#DescribeCodeReviewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.code_review


class DescribeCodeReviewResponse(TypedDict, closed=True):
    code_review: NotRequired["capo_codeguru_reviewer.types.code_review.CodeReview"]
    """<p>Information about the code review.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCodeReviewResponse:
    out: DescribeCodeReviewResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeReview") is not None:
        import capo_codeguru_reviewer.types.code_review

        out["code_review"] = capo_codeguru_reviewer.types.code_review._deserialize_json(
            data["CodeReview"]
        )
    return out
