"""Generated from Smithy shape ``com.amazonaws.devopsguru#DescribeFeedbackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.insight_feedback


class DescribeFeedbackResponse(TypedDict, closed=True):
    insight_feedback: NotRequired[
        "capo_devops_guru.types.insight_feedback.InsightFeedback"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFeedbackResponse:
    out: DescribeFeedbackResponse = {}  # type: ignore[typeddict-item]
    if data.get("InsightFeedback") is not None:
        import capo_devops_guru.types.insight_feedback

        out["insight_feedback"] = (
            capo_devops_guru.types.insight_feedback._deserialize_json(
                data["InsightFeedback"]
            )
        )
    return out
