"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplateAnswerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.answer_reason
    import capo_wellarchitected.types.choice_answer_summaries
    import capo_wellarchitected.types.choices
    import capo_wellarchitected.types.is_applicable
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.question_title
    import capo_wellarchitected.types.question_type
    import capo_wellarchitected.types.review_template_answer_status
    import capo_wellarchitected.types.selected_choices


class ReviewTemplateAnswerSummary(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    question_title: NotRequired[
        "capo_wellarchitected.types.question_title.QuestionTitle"
    ]
    choices: NotRequired["capo_wellarchitected.types.choices.Choices"]
    selected_choices: NotRequired[
        "capo_wellarchitected.types.selected_choices.SelectedChoices"
    ]
    choice_answer_summaries: NotRequired[
        "capo_wellarchitected.types.choice_answer_summaries.ChoiceAnswerSummaries"
    ]
    """<p>A list of selected choices to a question in the review template.</p>"""
    is_applicable: NotRequired["capo_wellarchitected.types.is_applicable.IsApplicable"]
    answer_status: NotRequired[
        "capo_wellarchitected.types.review_template_answer_status.ReviewTemplateAnswerStatus"
    ]
    """<p>The status of whether or not this question has been answered.</p>"""
    reason: NotRequired["capo_wellarchitected.types.answer_reason.AnswerReason"]
    """<p>The reason why a choice is not-applicable to a question in the review template.</p>"""
    question_type: NotRequired["capo_wellarchitected.types.question_type.QuestionType"]
    """<p>The type of question.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReviewTemplateAnswerSummary:
    out: ReviewTemplateAnswerSummary = {}  # type: ignore[typeddict-item]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("QuestionTitle") is not None:
        out["question_title"] = data["QuestionTitle"]
    if data.get("Choices") is not None:
        import capo_wellarchitected.types.choices

        out["choices"] = capo_wellarchitected.types.choices._deserialize_json(
            data["Choices"]
        )
    if data.get("SelectedChoices") is not None:
        import capo_wellarchitected.types.selected_choices

        out["selected_choices"] = (
            capo_wellarchitected.types.selected_choices._deserialize_json(
                data["SelectedChoices"]
            )
        )
    if data.get("ChoiceAnswerSummaries") is not None:
        import capo_wellarchitected.types.choice_answer_summaries

        out["choice_answer_summaries"] = (
            capo_wellarchitected.types.choice_answer_summaries._deserialize_json(
                data["ChoiceAnswerSummaries"]
            )
        )
    if data.get("IsApplicable") is not None:
        out["is_applicable"] = data["IsApplicable"]
    if data.get("AnswerStatus") is not None:
        import capo_wellarchitected.types.review_template_answer_status

        out["answer_status"] = (
            capo_wellarchitected.types.review_template_answer_status._deserialize_json(
                data["AnswerStatus"]
            )
        )
    if data.get("Reason") is not None:
        import capo_wellarchitected.types.answer_reason

        out["reason"] = capo_wellarchitected.types.answer_reason._deserialize_json(
            data["Reason"]
        )
    if data.get("QuestionType") is not None:
        import capo_wellarchitected.types.question_type

        out["question_type"] = (
            capo_wellarchitected.types.question_type._deserialize_json(
                data["QuestionType"]
            )
        )
    return out
