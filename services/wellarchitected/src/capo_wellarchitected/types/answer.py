"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Answer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.answer_reason
    import capo_wellarchitected.types.choice_answers
    import capo_wellarchitected.types.choices
    import capo_wellarchitected.types.display_text
    import capo_wellarchitected.types.helpful_resource_url
    import capo_wellarchitected.types.improvement_plan_url
    import capo_wellarchitected.types.is_applicable
    import capo_wellarchitected.types.jira_configuration
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.question_description
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.question_title
    import capo_wellarchitected.types.risk
    import capo_wellarchitected.types.selected_choices


class Answer(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    question_title: NotRequired[
        "capo_wellarchitected.types.question_title.QuestionTitle"
    ]
    question_description: NotRequired[
        "capo_wellarchitected.types.question_description.QuestionDescription"
    ]
    improvement_plan_url: NotRequired[
        "capo_wellarchitected.types.improvement_plan_url.ImprovementPlanUrl"
    ]
    helpful_resource_url: NotRequired[
        "capo_wellarchitected.types.helpful_resource_url.HelpfulResourceUrl"
    ]
    helpful_resource_display_text: NotRequired[
        "capo_wellarchitected.types.display_text.DisplayText"
    ]
    """<p>The helpful resource text to be displayed for a custom lens.</p> <p>This field does not apply to Amazon Web Services official lenses.</p>"""
    choices: NotRequired["capo_wellarchitected.types.choices.Choices"]
    selected_choices: NotRequired[
        "capo_wellarchitected.types.selected_choices.SelectedChoices"
    ]
    choice_answers: NotRequired[
        "capo_wellarchitected.types.choice_answers.ChoiceAnswers"
    ]
    """<p>A list of selected choices to a question in your workload.</p>"""
    is_applicable: NotRequired["capo_wellarchitected.types.is_applicable.IsApplicable"]
    risk: NotRequired["capo_wellarchitected.types.risk.Risk"]
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    reason: NotRequired["capo_wellarchitected.types.answer_reason.AnswerReason"]
    """<p>The reason why the question is not applicable to your workload.</p>"""
    jira_configuration: NotRequired[
        "capo_wellarchitected.types.jira_configuration.JiraConfiguration"
    ]
    """<p>Configuration of the Jira integration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Answer:
    out: Answer = {}  # type: ignore[typeddict-item]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("QuestionTitle") is not None:
        out["question_title"] = data["QuestionTitle"]
    if data.get("QuestionDescription") is not None:
        out["question_description"] = data["QuestionDescription"]
    if data.get("ImprovementPlanUrl") is not None:
        out["improvement_plan_url"] = data["ImprovementPlanUrl"]
    if data.get("HelpfulResourceUrl") is not None:
        out["helpful_resource_url"] = data["HelpfulResourceUrl"]
    if data.get("HelpfulResourceDisplayText") is not None:
        out["helpful_resource_display_text"] = data["HelpfulResourceDisplayText"]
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
    if data.get("ChoiceAnswers") is not None:
        import capo_wellarchitected.types.choice_answers

        out["choice_answers"] = (
            capo_wellarchitected.types.choice_answers._deserialize_json(
                data["ChoiceAnswers"]
            )
        )
    if data.get("IsApplicable") is not None:
        out["is_applicable"] = data["IsApplicable"]
    if data.get("Risk") is not None:
        import capo_wellarchitected.types.risk

        out["risk"] = capo_wellarchitected.types.risk._deserialize_json(data["Risk"])
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("Reason") is not None:
        import capo_wellarchitected.types.answer_reason

        out["reason"] = capo_wellarchitected.types.answer_reason._deserialize_json(
            data["Reason"]
        )
    if data.get("JiraConfiguration") is not None:
        import capo_wellarchitected.types.jira_configuration

        out["jira_configuration"] = (
            capo_wellarchitected.types.jira_configuration._deserialize_json(
                data["JiraConfiguration"]
            )
        )
    return out
