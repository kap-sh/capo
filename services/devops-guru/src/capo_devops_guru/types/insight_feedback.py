"""Generated from Smithy shape ``com.amazonaws.devopsguru#InsightFeedback``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.insight_feedback_option
    import capo_devops_guru.types.insight_id


class InsightFeedback(TypedDict, closed=True):
    id: NotRequired["capo_devops_guru.types.insight_id.InsightId"]
    """<p> The insight feedback ID. </p>"""
    feedback: NotRequired[
        "capo_devops_guru.types.insight_feedback_option.InsightFeedbackOption"
    ]
    """<p> The feedback provided by the customer. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InsightFeedback) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "feedback" in value:
        import capo_devops_guru.types.insight_feedback_option

        out["Feedback"] = (
            capo_devops_guru.types.insight_feedback_option._serialize_json(
                value["feedback"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InsightFeedback:
    out: InsightFeedback = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Feedback") is not None:
        import capo_devops_guru.types.insight_feedback_option

        out["feedback"] = (
            capo_devops_guru.types.insight_feedback_option._deserialize_json(
                data["Feedback"]
            )
        )
    return out
