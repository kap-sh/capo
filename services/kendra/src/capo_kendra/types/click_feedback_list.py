"""Generated from Smithy shape ``com.amazonaws.kendra#ClickFeedbackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.click_feedback

ClickFeedbackList: TypeAlias = list["capo_kendra.types.click_feedback.ClickFeedback"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClickFeedbackList) -> list:
    import capo_kendra.types.click_feedback

    out: list = []
    for item in value:
        out.append(capo_kendra.types.click_feedback._serialize_aws_json_1_1(item))
    return out
