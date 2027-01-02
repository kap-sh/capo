"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationFieldValueInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_field_value_information

RegistrationFieldValueInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_field_value_information.RegistrationFieldValueInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegistrationFieldValueInformationList:
    import capo_pinpoint_sms_voice_v2.types.registration_field_value_information

    out: RegistrationFieldValueInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_field_value_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
