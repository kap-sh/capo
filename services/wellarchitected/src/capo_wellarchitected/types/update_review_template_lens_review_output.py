"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateReviewTemplateLensReviewOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.review_template_lens_review
    import capo_wellarchitected.types.template_arn


class UpdateReviewTemplateLensReviewOutput(TypedDict, closed=True):
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""
    lens_review: NotRequired[
        "capo_wellarchitected.types.review_template_lens_review.ReviewTemplateLensReview"
    ]
    """<p>A lens review of a question.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateReviewTemplateLensReviewOutput:
    out: UpdateReviewTemplateLensReviewOutput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("LensReview") is not None:
        import capo_wellarchitected.types.review_template_lens_review

        out["lens_review"] = (
            capo_wellarchitected.types.review_template_lens_review._deserialize_json(
                data["LensReview"]
            )
        )
    return out
