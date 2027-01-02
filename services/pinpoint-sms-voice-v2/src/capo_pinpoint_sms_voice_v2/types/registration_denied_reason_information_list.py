"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationDeniedReasonInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_denied_reason_information

RegistrationDeniedReasonInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_denied_reason_information.RegistrationDeniedReasonInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegistrationDeniedReasonInformationList:
    import capo_pinpoint_sms_voice_v2.types.registration_denied_reason_information

    out: RegistrationDeniedReasonInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_denied_reason_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
