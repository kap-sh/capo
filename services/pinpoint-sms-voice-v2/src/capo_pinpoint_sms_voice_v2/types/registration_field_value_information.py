"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationFieldValueInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.field_path
    import capo_pinpoint_sms_voice_v2.types.registration_attachment_id_or_arn
    import capo_pinpoint_sms_voice_v2.types.select_choice_list
    import capo_pinpoint_sms_voice_v2.types.text_value


class RegistrationFieldValueInformation(TypedDict, closed=True):
    field_path: "capo_pinpoint_sms_voice_v2.types.field_path.FieldPath"
    """<p>The path to the registration form field. You can use <a>DescribeRegistrationFieldDefinitions</a> for a list of <b>FieldPaths</b>.</p>"""
    select_choices: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.select_choice_list.SelectChoiceList"
    ]
    """<p>An array of values for the form field.</p>"""
    text_value: NotRequired["capo_pinpoint_sms_voice_v2.types.text_value.TextValue"]
    """<p>The text data for a free form field.</p>"""
    registration_attachment_id: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.registration_attachment_id_or_arn.RegistrationAttachmentIdOrArn"
    ]
    """<p>The unique identifier for the registration attachment.</p>"""
    denied_reason: NotRequired["str"]
    """<p>A description of why the registration was denied.</p>"""
    feedback: NotRequired["str"]
    """<p>Generative AI feedback information provided for this specific field during the registration review process. This may include validation errors, suggestions for improvement, or additional requirements.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RegistrationFieldValueInformation:
    out: RegistrationFieldValueInformation = {}  # type: ignore[typeddict-item]
    if data.get("FieldPath") is not None:
        out["field_path"] = data["FieldPath"]
    else:
        out["field_path"] = ""
    if data.get("SelectChoices") is not None:
        import capo_pinpoint_sms_voice_v2.types.select_choice_list

        out["select_choices"] = (
            capo_pinpoint_sms_voice_v2.types.select_choice_list._deserialize_aws_json_1_0(
                data["SelectChoices"]
            )
        )
    if data.get("TextValue") is not None:
        out["text_value"] = data["TextValue"]
    if data.get("RegistrationAttachmentId") is not None:
        out["registration_attachment_id"] = data["RegistrationAttachmentId"]
    if data.get("DeniedReason") is not None:
        out["denied_reason"] = data["DeniedReason"]
    if data.get("Feedback") is not None:
        out["feedback"] = data["Feedback"]
    return out
