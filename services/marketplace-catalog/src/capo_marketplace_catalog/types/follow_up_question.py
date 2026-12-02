"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FollowUpQuestion``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.follow_up_question_justification
    import capo_marketplace_catalog.types.follow_up_question_text


class FollowUpQuestion(TypedDict, closed=True):
    question: (
        "capo_marketplace_catalog.types.follow_up_question_text.FollowUpQuestionText"
    )
    """<p>The question to answer.</p>"""
    justification: "capo_marketplace_catalog.types.follow_up_question_justification.FollowUpQuestionJustification"
    """<p>Why the question is asked.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FollowUpQuestion) -> dict:
    out: dict = {}
    out["Question"] = value["question"]
    out["Justification"] = value["justification"]
    return out


def deserialize_json(data: dict) -> FollowUpQuestion:
    out: FollowUpQuestion = {}  # type: ignore[typeddict-item]
    if data.get("Question") is not None:
        out["question"] = data["Question"]
    else:
        out["question"] = ""
    if data.get("Justification") is not None:
        out["justification"] = data["Justification"]
    else:
        out["justification"] = ""
    return out
