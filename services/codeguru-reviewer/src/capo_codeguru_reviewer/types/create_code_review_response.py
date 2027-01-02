"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#CreateCodeReviewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.code_review


class CreateCodeReviewResponse(TypedDict, closed=True):
    code_review: NotRequired["capo_codeguru_reviewer.types.code_review.CodeReview"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCodeReviewResponse:
    out: CreateCodeReviewResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeReview") is not None:
        import capo_codeguru_reviewer.types.code_review

        out["code_review"] = capo_codeguru_reviewer.types.code_review._deserialize_json(
            data["CodeReview"]
        )
    return out
