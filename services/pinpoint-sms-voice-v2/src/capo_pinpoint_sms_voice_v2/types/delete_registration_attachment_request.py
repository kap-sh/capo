"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DeleteRegistrationAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_attachment_id_or_arn


class DeleteRegistrationAttachmentRequest(TypedDict, closed=True):
    registration_attachment_id: "capo_pinpoint_sms_voice_v2.types.registration_attachment_id_or_arn.RegistrationAttachmentIdOrArn"
    """<p>The unique identifier for the registration attachment.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteRegistrationAttachmentRequest) -> dict:
    out: dict = {}
    out["RegistrationAttachmentId"] = value["registration_attachment_id"]
    return out
