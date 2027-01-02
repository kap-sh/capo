"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SubmitRegistrationVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_id_or_arn


class SubmitRegistrationVersionRequest(TypedDict, closed=True):
    registration_id: (
        "capo_pinpoint_sms_voice_v2.types.registration_id_or_arn.RegistrationIdOrArn"
    )
    """<p>The unique identifier for the registration.</p>"""
    aws_review: NotRequired["bool"]
    """<p>Set to true to request AWS review of the registration. When enabled, AWS will perform additional validation and review of the registration submission before processing.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubmitRegistrationVersionRequest) -> dict:
    out: dict = {}
    out["RegistrationId"] = value["registration_id"]
    if "aws_review" in value:
        out["AwsReview"] = value["aws_review"]
    return out
