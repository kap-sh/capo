"""Generated from Smithy shape ``com.amazonaws.sesv2#Complaint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.complaint_feedback_type
    import capo_sesv2.types.complaint_sub_type


class Complaint(TypedDict, closed=True):
    complaint_sub_type: NotRequired[
        "capo_sesv2.types.complaint_sub_type.ComplaintSubType"
    ]
    """<p> Can either be <code>null</code> or <code>OnAccountSuppressionList</code>. If the value is <code>OnAccountSuppressionList</code>, SES accepted the message, but didn't attempt to send it because it was on the account-level suppression list. </p>"""
    complaint_feedback_type: NotRequired[
        "capo_sesv2.types.complaint_feedback_type.ComplaintFeedbackType"
    ]
    """<p> The value of the <code>Feedback-Type</code> field from the feedback report received from the ISP. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Complaint:
    out: Complaint = {}  # type: ignore[typeddict-item]
    if data.get("ComplaintSubType") is not None:
        out["complaint_sub_type"] = data["ComplaintSubType"]
    if data.get("ComplaintFeedbackType") is not None:
        out["complaint_feedback_type"] = data["ComplaintFeedbackType"]
    return out
