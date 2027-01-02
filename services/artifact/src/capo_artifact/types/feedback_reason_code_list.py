"""Generated from Smithy shape ``com.amazonaws.artifact#FeedbackReasonCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_artifact.types.feedback_reason_code

FeedbackReasonCodeList: TypeAlias = list[
    "capo_artifact.types.feedback_reason_code.FeedbackReasonCode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeedbackReasonCodeList) -> list:
    import capo_artifact.types.feedback_reason_code

    out: list = []
    for item in value:
        out.append(capo_artifact.types.feedback_reason_code._serialize_json(item))
    return out
