"""Generated from Smithy shape ``com.amazonaws.devopsguru#PutFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.insight_feedback


class PutFeedbackRequest(TypedDict, closed=True):
    insight_feedback: NotRequired[
        "capo_devops_guru.types.insight_feedback.InsightFeedback"
    ]
    """<p> The feedback from customers is about the recommendations in this insight. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutFeedbackRequest) -> dict:
    out: dict = {}
    if "insight_feedback" in value:
        import capo_devops_guru.types.insight_feedback

        out["InsightFeedback"] = (
            capo_devops_guru.types.insight_feedback._serialize_json(
                value["insight_feedback"]
            )
        )
    return out
