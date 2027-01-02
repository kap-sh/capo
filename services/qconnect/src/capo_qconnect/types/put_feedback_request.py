"""Generated from Smithy shape ``com.amazonaws.qconnect#PutFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.content_feedback_data
    import capo_qconnect.types.target_type
    import capo_qconnect.types.uuid
    import capo_qconnect.types.uuid_or_arn


class PutFeedbackRequest(TypedDict, closed=True):
    assistant_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the Amazon Q in Connect assistant.</p>"""
    target_id: "capo_qconnect.types.uuid.Uuid"
    """<p>The identifier of the feedback target.</p>"""
    target_type: "capo_qconnect.types.target_type.TargetType"
    """<p>The type of the feedback target.</p>"""
    content_feedback: "capo_qconnect.types.content_feedback_data.ContentFeedbackData"
    """<p>Information about the feedback provided.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutFeedbackRequest) -> dict:
    out: dict = {}
    out["targetId"] = value["target_id"]
    out["targetType"] = value["target_type"]
    import capo_qconnect.types.content_feedback_data

    out["contentFeedback"] = capo_qconnect.types.content_feedback_data._serialize_json(
        value["content_feedback"]
    )
    return out
