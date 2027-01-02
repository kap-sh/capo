"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListReviewTemplateAnswersOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.review_template_answer_summaries
    import capo_wellarchitected.types.template_arn


class ListReviewTemplateAnswersOutput(TypedDict, closed=True):
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The ARN of the review template.</p>"""
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    answer_summaries: NotRequired[
        "capo_wellarchitected.types.review_template_answer_summaries.ReviewTemplateAnswerSummaries"
    ]
    """<p>List of answer summaries of a lens review in a review template.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReviewTemplateAnswersOutput:
    out: ListReviewTemplateAnswersOutput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("AnswerSummaries") is not None:
        import capo_wellarchitected.types.review_template_answer_summaries

        out["answer_summaries"] = (
            capo_wellarchitected.types.review_template_answer_summaries._deserialize_json(
                data["AnswerSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
