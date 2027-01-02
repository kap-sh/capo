"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateReviewTemplateAnswerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.review_template_answer
    import capo_wellarchitected.types.template_arn


class UpdateReviewTemplateAnswerOutput(TypedDict, closed=True):
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    answer: NotRequired[
        "capo_wellarchitected.types.review_template_answer.ReviewTemplateAnswer"
    ]
    """<p>An answer of the question.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateReviewTemplateAnswerOutput:
    out: UpdateReviewTemplateAnswerOutput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("Answer") is not None:
        import capo_wellarchitected.types.review_template_answer

        out["answer"] = (
            capo_wellarchitected.types.review_template_answer._deserialize_json(
                data["Answer"]
            )
        )
    return out
