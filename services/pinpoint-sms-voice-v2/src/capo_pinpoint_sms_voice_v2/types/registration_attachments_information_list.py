"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationAttachmentsInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_attachments_information

RegistrationAttachmentsInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_attachments_information.RegistrationAttachmentsInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegistrationAttachmentsInformationList:
    import capo_pinpoint_sms_voice_v2.types.registration_attachments_information

    out: RegistrationAttachmentsInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_attachments_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
